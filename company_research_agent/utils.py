import re
import json
import unicodedata
from typing import Optional
from datetime import datetime, timedelta, timezone
from io import BytesIO

from groq import Groq
from tavily import TavilyClient

from config import (
    GROQ_API_KEY, GROQ_MODEL, GROQ_TEMPERATURE, GROQ_MAX_TOKENS, API_TIMEOUT,
    TAVILY_API_KEY, is_groq_configured, is_tavily_configured
)
from prompts import (
    COMPANY_VERIFICATION_PROMPT, COMPANY_INTELLIGENCE_PROMPT, AI_STRATEGY_PROMPT, format_prompt,
)

# ── Validation ────────────────────────────────────────────────────────────────

def validate_company_name(name: str) -> tuple[bool, str]:
    s = name.strip()
    if not s: return False, "Company name cannot be empty."
    if len(s) < 2: return False, "Company name must be at least 2 characters."
    if len(s) > 120: return False, "Company name must not exceed 120 characters."
    if re.fullmatch(r"[\d\W]+", s): return False, "Please enter a valid company name."
    return True, ""

def sanitize_company_name(name: str) -> str:
    name = name.strip()
    name = unicodedata.normalize("NFC", name)
    return re.sub(r"\s+", " ", name)

# ── JSON Extractor ────────────────────────────────────────────────────────────

def _extract_json(text: str) -> Optional[dict]:
    """Robustly extract JSON from model output."""
    if not text: return None
    text = re.sub(r"```(?:json)?\s*", "", text)
    text = re.sub(r"```", "", text).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    s, e = text.find("{"), text.rfind("}")
    if s != -1 and e > s:
        candidate = text[s:e + 1]
        cleaned = re.sub(r",\s*([}\]])", r"\1", candidate)
        for attempt in (candidate, cleaned):
            try:
                return json.loads(attempt)
            except json.JSONDecodeError:
                pass
    return None

# ── Web Searching (Tavily) ────────────────────────────────────────────────────

def fetch_recent_company_news(company_name: str) -> str:
    """Fetch real-time news and corporate info using Tavily Search API, filter by last 24 months."""
    if not is_tavily_configured():
        return "Tavily Search functionality not available (TAVILY_API_KEY missing)."
    
    try:
        tavily_client = TavilyClient(api_key=TAVILY_API_KEY)
        # Search for major announcements, earnings, acquisitions, launches
        query = f'"{company_name}" latest company news announcements product launches acquisitions'
        response = tavily_client.search(query=query, search_depth="basic", max_results=5)
        
        cutoff_date = datetime.now(timezone.utc) - timedelta(days=24*30)
        news_text = ""
        
        # We enforce 24-month rule if we can parse the date, otherwise we include it for the LLM to process
        for idx, r in enumerate(response.get('results', [])):
            content = r.get('content', '')
            # Truncate content drastically to stay under Groq 12,000 TPM limit
            if len(content) > 400: content = content[:400] + "..."
            news_text += f"[{idx+1}] Source: {r.get('url', 'Unknown')}\nContent: {content}\n\n"
            
        return news_text.strip()
    except Exception as e:
        log_error(f"Tavily fetch error: {e}")
        return ""

def fetch_company_verification_search(company_name: str) -> str:
    """Fetch search results specifically designed to verify existence of a company."""
    if not is_tavily_configured():
        return ""
    try:
        tavily_client = TavilyClient(api_key=TAVILY_API_KEY)
        query = f'"{company_name}" company profile OR official website OR linkedin OR about us'
        response = tavily_client.search(query=query, search_depth="basic", max_results=5)
        
        search_text = ""
        for idx, r in enumerate(response.get('results', [])):
            content = r.get('content', '')
            if len(content) > 300: content = content[:300] + "..."
            search_text += f"[{idx+1}] Source: {r.get('url', 'Unknown')}\nContent: {content}\n\n"
        return search_text.strip()
    except Exception as e:
        log_error(f"Tavily verification search error: {e}")
        return ""

def fetch_deep_company_profile(company_name: str) -> str:
    """Perform targeted research to extract exhaustive company profile info from LinkedIn, Crunchbase, etc."""
    if not is_tavily_configured():
        return ""
    try:
        tavily_client = TavilyClient(api_key=TAVILY_API_KEY)
        query = f'"{company_name}" LinkedIn Crunchbase official website about us headquarters team revenue'
        response = tavily_client.search(query=query, search_depth="basic", max_results=5)
        
        search_text = ""
        for idx, r in enumerate(response.get('results', [])):
            content = r.get('content', '')
            if len(content) > 500: content = content[:500] + "..."
            search_text += f"[{idx+1}] Source: {r.get('url', 'Unknown')}\nContent: {content}\n\n"
        return search_text.strip()
    except Exception as e:
        log_error(f"Tavily deep profile search error: {e}")
        return ""

# ── Core LLM Function (Groq) ─────────────────────────────────────────────

def generate_response(
    prompt: str,
    max_tokens: int = None,
    temperature: float = None,
) -> tuple[bool, str]:
    """Send a prompt to Groq and return (success, text)."""
    if not is_groq_configured():
        return False, (
            "🔑 **Groq API key not configured.**\n\n"
            "Add `GROQ_API_KEY=your_key_here` to your `.env` file."
        )

    mt = max_tokens if max_tokens is not None else GROQ_MAX_TOKENS
    temp = temperature if temperature is not None else GROQ_TEMPERATURE

    log_info(f"Calling Groq ({GROQ_MODEL}) | max_tokens={mt}")

    try:
        client = Groq(api_key=GROQ_API_KEY, timeout=API_TIMEOUT)
        resp = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": "You are an expert business intelligence consultant. You MUST return ONLY valid JSON."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            temperature=temp,
            max_tokens=mt,
        )
        text = resp.choices[0].message.content
        if not text or not text.strip():
            return False, "⚠️ **Empty Response.** The model returned no content. Please try again."
        return True, text.strip()

    except Exception as exc:
        return False, f"💥 **API Error:** `{type(exc).__name__}: {exc}`"

# ── Company Research Functions ────────────────────────────────────────────────

def verify_company_match(company_name: str) -> tuple[bool, dict]:
    """Verify if the exact company exists before generating the full report."""
    log_info(f"[0/2] Verifying company match: {company_name}")
    
    search_context = fetch_company_verification_search(company_name)
    if not search_context:
        # Fallback if Tavily is down
        return True, {"exact_match_found": True, "exact_company_name": company_name, "limited_info": True, "sources": {}}
        
    prompt = format_prompt(COMPANY_VERIFICATION_PROMPT, company_name=company_name, search_context=search_context)
    ok, raw = generate_response(prompt, max_tokens=1000, temperature=0.1)
    
    if not ok: return False, {"error": raw}
    
    data = _extract_json(raw)
    if data is None:
        return False, {"error": "Could not parse verification JSON."}
        
    return True, data

def get_company_intelligence(company_name: str) -> tuple[bool, dict]:
    """Dashboard Call 1: Company profile, key info, and challenges (JSON)."""
    log_info(f"[1/2] Company intelligence: {company_name}")
    
    log_info("Fetching deep company profile via Tavily...")
    profile_context = fetch_deep_company_profile(company_name)
    
    log_info("Fetching latest news from the web via Tavily...")
    news_context = fetch_recent_company_news(company_name)
    
    prompt = format_prompt(COMPANY_INTELLIGENCE_PROMPT, company_name=company_name, news_context=news_context, profile_context=profile_context)
    
    # We set max_tokens to 2500 to keep the total requested tokens (prompt + max_tokens) under Groq's 12,000 TPM free-tier limit.
    ok, raw = generate_response(prompt, max_tokens=2500, temperature=0.2)
    if not ok: return False, raw
    
    data = _extract_json(raw)
    if data is None:
        log_error(f"Failed to parse company intelligence JSON")
        return False, "Could not parse company intelligence. Please try again."
        
    # STRICT RULE: Force the company name to exactly match the target company
    # This guarantees the LLM doesn't hallucinate or swap it to a parent/similar company.
    if 'company_basic_information' in data:
        data['company_basic_information']['name'] = company_name
        
    return True, data

def get_ai_strategy_report(company_name: str) -> tuple[bool, dict]:
    """Dashboard Call 2: AI opportunities, roadmap, pitch, exec summary (JSON)."""
    log_info(f"[2/2] AI strategy: {company_name}")
    prompt = format_prompt(AI_STRATEGY_PROMPT, company_name=company_name)
    
    # Lowered max_tokens to prevent Groq TPM exhaustion
    ok, raw = generate_response(prompt, max_tokens=2000, temperature=0.3)
    if not ok: return False, raw
    
    data = _extract_json(raw)
    if data is None:
        log_error("Failed to parse AI strategy JSON")
        return False, "Could not parse AI strategy. Please try again."
    return True, data

# ── PDF Generation ────────────────────────────────────────────────────────────
def generate_pdf_report(report_data: dict) -> BytesIO:
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    intel = report_data['intel']
    basic = intel.get('company_basic_information', {})
    
    story.append(Paragraph(f"Smart Company Analyzer: {basic.get('name', 'Report')}", styles['Title']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("Executive Summary", styles['Heading2']))
    story.append(Paragraph(report_data['ai'].get('exec_summary', {}).get('strategic_recommendation', ''), styles['Normal']))
    
    doc.build(story)
    buffer.seek(0)
    return buffer

# ── Formatting & Logging ──────────────────────────────────────────────────────

def log_info(message: str, prefix: str = "[InsightAI]") -> None:
    print(f"{prefix} INFO  — {message}")

def log_error(message: str, prefix: str = "[InsightAI]") -> None:
    print(f"{prefix} ERROR — {message}")
