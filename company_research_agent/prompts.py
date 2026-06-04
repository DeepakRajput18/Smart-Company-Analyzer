"""prompts.py — Smart Company Analyzer Prompt Templates"""

# ── Verification Call: Company Matching ───────────────────────────────────────
COMPANY_VERIFICATION_PROMPT = """\
You are an expert corporate researcher. The user wants to analyze the exact company: "{company_name}".
Your task is to review the web search results below and verify if this exact company exists.

Search Context:
{search_context}

STRICT RULES:
1. Do NOT automatically substitute a larger or similar company if the exact company has limited data.
2. "Udana Labs" must match "Udana Labs", not "Ubuntu" or "Udacity".
3. If it's a small company or has limited public info, that is FINE. We just need to know if it exists.
4. If multiple similar companies share this name, list them in `partial_matches`.

Reply with ONLY valid JSON:
{{
  "exact_match_found": true/false,
  "exact_company_name": "Matched name if true, null if false",
  "limited_info": true/false, // True if the company exists but has very little public data
  "sources": {{
    "official_website_found": true/false,
    "linkedin_found": true/false,
    "company_profile_found": true/false
  }},
  "partial_matches": [
    {{
      "name": "Company Name",
      "description": "Brief description of this company"
    }}
  ] // Populate ONLY if exact_match_found is false but similar companies exist. Otherwise empty list [].
}}
"""

# ── Dashboard Call 1: Company Intelligence ────────────────────────────────────
COMPANY_INTELLIGENCE_PROMPT = """\
You are a senior business intelligence analyst. Research company: {company_name}

Reply with ONLY valid JSON — no explanation, no markdown, no code blocks:

{{
  "company_basic_information": {{
    "name": "full name", "ceo_name": "exact name", "ceo_start_date": "Exact Month Year", "founders": "Names", "founded_date": "Exact Date/Year", "hq_address": "Complete street address, city, state, zip, country", "website": "url", "industry": "industry", "company_type": "Public/Private", "employee_count": "exact number", "revenue": "Value in USD and converted INR (e.g. $X Billion / ₹Y Lakh Crore)", "market_cap": "Value in USD and converted INR", "stock_symbol": "TICKER", "num_countries": "number"
  }},
  "health_score": 85,
  "top_challenge": "one sentence top challenge",
  "overview": "3-sentence executive overview covering business model, market position, and strategic identity",
  "offices": [
    {{"name": "HQ or Campus Name", "full_address": "Street address", "city": "City", "state": "State", "country": "Country"}}
  ],
  "products": [{{"name": "exact product name", "description": "detailed description"}}],
  "developments": [
    {{"event_title": "Event name", "date": "Month Year", "detailed_description": "Detailed description of the event", "business_impact": "Detailed explanation of business impact", "source": "Information Source"}}
  ],
  "expansions": ["detailed strategic initiative"],
  "challenges": [
    {{"title": "Title", "why_it_matters": "Reasoning", "current_impact": "Impact", "future_risk": "Risk", "business_consequences": "Consequences"}}
  ]
}}

Requirements: 
- DATA QUALITY: Use latest available information, exact dates, exact product names, exact executive names, exact office locations. DO NOT use generic statements like "Global presence" or "New product introduced".
- REVENUE FORMAT: All financial figures (revenue, profit, valuation, market cap) MUST be displayed in Indian Rupees (₹), showing both original currency and converted INR value. Use Indian numbering format (e.g., ₹1,00,000, ₹1 Crore, ₹1,000 Crore, ₹1 Lakh Crore). Do not use scientific notation.
- Exactly 3 challenges (the top 3 most critical).
- Ensure offices array includes headquarters, regional offices, and major campuses with full addresses.
- If it is a small company with LIMITED public info, use the PROFILE CONTEXT to extract the known facts (LinkedIn, Crunchbase, Website). Do NOT invent revenue, employees, funding, CEO, or offices. If absolutely no info is found after exhausting the context, write "Information not found from verified public sources." instead of "N/A" or "Not publicly disclosed".
- RECENT DEVELOPMENTS: Extract up to the top 5 most important recent developments strictly from the WEB NEWS CONTEXT below. Do NOT use your training data alone. Prioritize official announcements, acquisitions, and major launches. ALL events must be strictly within the last 24 months (2024-2026). If the context has no valid recent events, return an empty array [] for developments. Sort newest first.

--- PROFILE CONTEXT (LinkedIn, Crunchbase, Official Website) ---
{profile_context}

--- WEB NEWS CONTEXT (Recent Developments) ---
{news_context}
"""

# ── Dashboard Call 2: AI Strategy ─────────────────────────────────────────────
AI_STRATEGY_PROMPT = """\
You are an AI strategy consultant. Company: {company_name}

Reply with ONLY valid JSON — no explanation, no markdown, no code blocks:

{{
  "ai_readiness_score": 70,
  "top_ai_opportunity": "one sentence top opportunity",
  "strategic_recommendation": "one sentence recommendation",
  "opportunities": [
    {{"business_problem": "Specific problem", "recommended_ai_solution": "Specific solution", "why_this_solution": "Detailed reasoning", "expected_benefits": "Detailed benefits", "estimated_business_impact": "Impact details", "priority_level": "High/Medium"}}
  ],
  "ceo_pitch": {{
    "ceo_name": "Exact Name",
    "subject": "Meeting Proposal for CEO",
    "personalized_intro": "Personalized 2-sentence intro",
    "why_we_reached_out": "Reason with business context",
    "opportunities_identified": "Detailed opportunities",
    "recommended_ai_solutions": "Detailed solutions",
    "expected_business_impact": "Detailed impact",
    "closing_statement": "Professional closing"
  }},
  "key_takeaways": {{
    "biggest_business_strength": "Strength with reasoning",
    "biggest_business_risk": "Risk with reasoning",
    "most_valuable_ai_opportunity": "Opportunity with reasoning",
    "recommended_immediate_action": "Action with reasoning",
    "long_term_strategic_recommendation": "Recommendation with reasoning"
  }}
}}

Requirements:
- Exactly 3 AI opportunities (the top 3 highest impact). Provide detailed business-focused recommendations, avoiding generic AI suggestions.
- All financial figures (revenue, profit, valuation, market cap, ROI) MUST be displayed in Indian Rupees (₹), showing both original currency and converted INR value. Use Indian numbering format (e.g., ₹1 Crore).
- Key Takeaways should contain deep executive insights and reasoning, not generic conclusions.
- DATA QUALITY: Mention exact dates, exact names, exact products, and specific business events.
"""

def format_prompt(template: str, **kwargs) -> str:
    """Format a prompt template with keyword arguments."""
    try:
        return template.format(**kwargs)
    except KeyError as exc:
        raise KeyError(f"Missing prompt variable: {exc}") from exc
