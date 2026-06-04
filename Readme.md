# Smart Company Analyzer – Technical Architecture & Documentation

## Table of Contents
1. [Executive Summary](#1-executive-summary)
2. [Strategic Approach: Research-First Methodology](#2-strategic-approach-research-first-methodology)
3. [System Architecture](#3-system-architecture)
4. [AI Tools Used](#4-ai-tools-used)
5. [Component Breakdown](#5-component-breakdown)
6. [Challenges & Technical Solutions](#6-challenges--technical-solutions)
7. [Local Deployment Guide](#7-local-deployment-guide)

---

## 1. Executive Summary

**Smart Company Analyzer** is an AI-powered corporate intelligence platform designed to generate McKinsey/BCG-style business reports in real-time. Unlike traditional conversational AI tools that rely on outdated, pre-trained datasets, this platform utilizes a live **Retrieval-Augmented Generation (RAG)** architecture. 

By autonomously orchestrating live web searches and analyzing the scraped data using a high-speed Large Language Model (LLM), the platform generates highly accurate, verified, and beautifully formatted intelligence dashboards. It is specifically engineered to handle everything from Fortune 500 corporations to newly founded, stealth-mode startups without hallucinating data.

---

## 2. Strategic Approach: Research-First Methodology

### The Problem with Standard AI
Native LLMs suffer from a "knowledge cutoff" and a tendency to hallucinate. If a user asks a standard AI about a startup founded 6 months ago, the AI might invent a fake CEO, guess the revenue, or substitute the company with a completely different, famous corporation.

### The Solution: Autonomous RAG
To solve this, the Smart Company Analyzer enforces a **Research-First Pipeline**. The LLM is stripped of its authority to guess facts; instead, it acts purely as a reasoning and formatting engine.
1. **Target Lock:** The system validates the exact company name and verifies its existence on the live web.
2. **Context Scraping:** The system acts as a web crawler, fetching the exact text from the company's Official Website, LinkedIn, Crunchbase, and recent news articles.
3. **Data Synthesis:** This massive block of factual text is fed into the LLM, alongside strict instructions to *only* extract data found in the provided text.

---

## 3. System Architecture

The application is built on a modular, multi-tier architecture, utilizing a seamless integration of Python, Streamlit, Groq, and Tavily.

### 3.1 Frontend Presentation Layer (Streamlit)
* **Framework:** Streamlit (Python)
* **UI/UX Design:** Implements a premium, dark-mode aesthetic utilizing custom HTML/CSS injections. Features include glassmorphism, gradient text headers, floating metric cards, and responsive grid layouts.
* **State Management:** Utilizes `st.session_state` to handle the multi-step verification process (e.g., displaying partial matches before generating the report) without losing data during Streamlit's required page reruns.

### 3.2 Backend Orchestration Layer
* **Role:** Acts as the controller, managing API routing, data sanitization, and workflow progression.
* **Execution Flow:** Ensures the pipeline runs synchronously: Name Validation ➔ Web Verification ➔ Profile Extraction ➔ News Scraping ➔ AI Strategy Generation ➔ Dashboard Rendering.

### 3.3 Intelligence Engine (Groq LPU)
* **Model:** `Llama-3.3-70b-versatile` via the **Groq API**.
* **Why Groq?** Groq utilizes specialized Language Processing Units (LPUs) rather than traditional GPUs. This allows the 70 Billion parameter model to process massive amounts of web-scraped context and generate structured JSON outputs at unparalleled speeds (often exceeding 300 tokens per second).

### 3.4 Live Web Extraction Module (Tavily)
* **Engine:** **Tavily Search API**, an AI-centric search engine.
* **Why Tavily?** Standard search APIs (like Google Custom Search) only return URLs and meta-descriptions. Tavily actually visits the URLs, reads the DOM, and extracts clean, markdown-formatted text content perfectly suited for LLM context windows.

---

## 4. AI Tools Used

The Smart Company Analyzer relies entirely on cutting-edge AI technologies to generate its intelligence reports. By combining the strengths of an advanced language model with an AI-focused search engine, it ensures the data is both deeply analytical and factually current.

*   **Groq API (Llama-3.3-70b-versatile):** 
    *   **Role:** The core brain of the platform. It handles all natural language processing, data extraction, JSON formatting, and strategic AI generation.
    *   **Why we chose it:** Originally, the project used Anthropic Claude. We migrated to Groq because its LPU (Language Processing Unit) architecture delivers staggering inference speeds (often over 300 tokens per second). This allows the massive executive reports to be generated in seconds rather than minutes.
*   **Tavily Search API:** 
    *   **Role:** The real-time web crawler. It bypasses the LLM's knowledge cutoff date.
    *   **Why we chose it:** Standard search engines (like Google) return links. Tavily is an AI-centric search engine built specifically for RAG (Retrieval-Augmented Generation) agents. It automatically visits websites, reads the content, and returns clean text data perfectly formatted for the LLM context window.

---

## 5. Component Breakdown

The codebase is cleanly separated into dedicated modules to ensure maintainability:

### `app.py`
The main entry point and UI renderer.
* Renders the sidebar, hero section, and interactive inputs.
* Handles the interactive "Verification Match" UI, allowing users to select the correct company if multiple entities share the same name.
* Dynamically parses the final JSON data and injects it into custom HTML templates to render the Business Intelligence and AI Strategy dashboards.

### `utils.py`
The core logic and integration engine.
* Houses the `TavilyClient` initialization and customized search algorithms (`fetch_company_verification_search`, `fetch_deep_company_profile`, `fetch_recent_company_news`).
* Manages the `Groq` client API calls, enforcing strict `response_format={"type": "json_object"}`.
* Contains robust error handling and regex-based JSON extraction fallback mechanisms (`_extract_json`) to ensure UI stability.

### `prompts.py`
The central repository for AI instructions.
* **`COMPANY_VERIFICATION_PROMPT`**: Instructs the AI to verify if the scraped text confirms the existence of the company, or if it found partial/similar matches.
* **`COMPANY_INTELLIGENCE_PROMPT`**: A massive, highly-engineered system prompt that forces the LLM to extract data strictly from the injected `profile_context` and `news_context`. It dictates the exact JSON schema the UI requires.
* **`AI_STRATEGY_PROMPT`**: Focuses on generating actionable, tailored AI integration strategies for the specific company based on their industry and scale.

### `config.py` & `.env`
Environment and dependency management.
* Handles the secure loading of `GROQ_API_KEY` and `TAVILY_API_KEY`.
* Defines global constants such as timeout limits, max token allocations, and model selection.

---

## 6. Challenges & Technical Solutions

During development, several complex hurdles were overcome to ensure enterprise-grade reliability:

### 6.1 Challenge: AI Hallucinations & Identity Switching
**The Problem:** When users searched for obscure startups (e.g., "Udana Labs"), the LLM would assume the user made a typo, substitute the target with a famous company (like "Udacity"), and generate a completely fake report.
**The Solution:** 
1. **Pre-flight Verification:** Implemented a targeted search step before report generation. If the exact company isn't found, the pipeline halts and presents a list of "Did you mean?" options.
2. **Programmatic Hard-Override:** To achieve mathematically 0% hallucination on the report title, `utils.py` intercepts the JSON returned by Groq and physically overwrites the `name` field with the exact string the user verified, ignoring any LLM deviations.

### 6.2 Challenge: Groq Rate Limits & Token Exhaustion
**The Problem:** Feeding 30 highly detailed, full-text webpage results from Tavily into a 70B model resulted in prompts exceeding 12,000 tokens per run. This rapidly exhausted Groq's free-tier limit of 100,000 Tokens Per Day (TPD), causing `429 Rate Limit` errors after just ~8 searches.
**The Solution:** 
The Tavily search parameters were heavily optimized. `search_depth` was reduced from "advanced" to "basic", maximum URLs scraped per query were lowered from 15 to 5, and Python string truncation was implemented to cap each source at 600 characters. This slashed the context window cost to ~2,500 tokens per generation without sacrificing report quality, allowing for 40+ reports per day.

### 6.3 Challenge: Low-Quality Data Extraction for Small Startups
**The Problem:** The model frequently defaulted to "Not publicly disclosed" for basic metrics (CEO, Revenue) for small companies, missing data that was actually available on LinkedIn or Crunchbase simply because those domains weren't prioritized in standard news searches.
**The Solution:** 
Created a dedicated `fetch_deep_company_profile()` algorithm that forces Tavily to search *exclusively* for keywords like "LinkedIn", "Crunchbase", "Team", and "About Us". This highly relevant text is injected into the LLM with strict prompt instructions: *"Do NOT invent data. Extract from the provided Profile Context. Only if entirely missing, output 'Information not found from verified public sources'."*

### 6.4 Challenge: JSON UI Crashing
**The Problem:** Streamlit relies on exact dictionary keys to populate the dashboard. If the LLM included markdown conversational text (e.g., "Here is your JSON: ```json ... ```"), the python `json.loads()` parser would fail, crashing the entire web app.
**The Solution:** 
Configured the Groq API call with native `response_format={"type": "json_object"}` to guarantee syntax. As a secondary failsafe, built a Regex extraction pipeline (`_extract_json`) that hunts through the response string, isolates the first `{` and last `}`, and securely parses the data.

---

## 7. Local Deployment Guide

To run the Smart Company Analyzer on your local machine:

### Prerequisites
* Python 3.9 or higher
* Valid API keys for Groq and Tavily

### Installation
1. Navigate to the project directory:
   ```bash
   cd "company_research_agent"
   ```
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

### Environment Configuration
1. Create a `.env` file in the root of the `company_research_agent` directory.
2. Add your API keys:
   ```env
   GROQ_API_KEY=gsk_your_groq_api_key_here
   TAVILY_API_KEY=tvly_your_tavily_api_key_here
   ```

### Execution
Run the Streamlit server using the following command:
```bash
streamlit run app.py
```
The dashboard will automatically launch in your default web browser at `http://localhost:8501`.
