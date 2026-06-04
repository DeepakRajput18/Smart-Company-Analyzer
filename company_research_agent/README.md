# 🔍 InsightAI – AI-Powered Company Research & Recommendation Agent

> **AI/ML Internship Assessment Project** · Phase 2 · Groq + LLaMA 3.3 70B

---

## 📌 Project Name

**InsightAI – AI-Powered Company Research & Recommendation Agent**

---

## 🎯 Project Objective

InsightAI is an intelligent business research assistant that accepts a company
name as input and generates a comprehensive, AI-powered business intelligence
report using the **Groq API** with the **LLaMA 3.3 70B** model.

**Phase 2 delivers:**

| Section | Description |
|---------|-------------|
| **Company Overview** | Background, founding, and mission |
| **Industry** | Sector classification and market category |
| **Major Products & Services** | Core offerings and business lines |
| **Geographic Presence** | Countries/regions of operation |
| **Company Scale** | Employee count, revenue, valuation |
| **Recent Developments** | Latest news, product launches, milestones |

---

## 🗂️ Project Structure

```
company_research_agent/
│
├── app.py              ← Streamlit UI (entry point)
├── config.py           ← API key & model configuration
├── prompts.py          ← LLM prompt templates
├── utils.py            ← Groq API functions & helpers
├── requirements.txt    ← Python dependencies
├── .env                ← Your API key (DO NOT commit)
├── .gitignore          ← Excludes .env and other secrets
├── README.md           ← This file
└── assets/             ← Static assets (logos, images)
```

---

## 🔑 How to Get a Groq API Key

1. Go to **[console.groq.com/keys](https://console.groq.com/keys)**
2. Sign in or create a **free account**
3. Click **"Create API Key"**
4. Give it a name (e.g. `InsightAI`)
5. Copy the generated key — you'll use it in the next step

> **Note:** Groq's free tier offers generous rate limits and blazing-fast
> inference — ideal for development and demos.

---

## ⚙️ How to Configure `.env`

Open the `.env` file in the project root and replace the placeholder:

```env
# Required
GROQ_API_KEY=your_actual_groq_api_key_here

# Optional overrides (uncomment to customise)
# GROQ_MODEL=llama-3.3-70b-versatile
# GROQ_TEMPERATURE=0.4
# GROQ_MAX_TOKENS=2048
# GROQ_TIMEOUT=60
```

> ⚠️ **Never share or commit your `.env` file.**
> It is already listed in `.gitignore` to prevent accidental exposure.

---

## ⚙️ Installation Steps

### Prerequisites

- Python **3.10 or higher**
- `pip` package manager
- A virtual environment tool (`venv` or `conda`) — recommended

---

### Step 1 — Navigate to the project directory

```bash
cd company_research_agent
```

### Step 2 — Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure your API key

Edit `.env` and replace the placeholder with your real Groq API key:

```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

---

## ▶️ How to Run

```bash
streamlit run app.py
```

The application opens in your browser at:

```
http://localhost:8501
```

**Usage:**
1. Enter a company name (e.g. `Apple`, `Tesla`, `Infosys`, `OpenAI`)
2. Click **🚀 Generate Report**
3. Wait ~3–8 seconds while Groq researches the company
4. View the full structured markdown report

---

## 🚦 Error Handling

| Scenario | Response |
|----------|---------|
| Empty company name | Client-side validation error before API call |
| Missing API key | Amber warning banner at page load |
| Invalid API key (HTTP 401) | Clear fix instructions displayed |
| Rate limit hit (HTTP 429) | Wait guidance with retry instructions |
| Service unavailable (HTTP 503) | Network troubleshooting tip |
| Request timeout | Retry suggestion with timeout value |
| Empty model response | Descriptive retry message |
| Unexpected error | Full error type and message displayed |

---

## 🧩 Phase Roadmap

| Phase | Feature | Status |
|-------|---------|--------|
| **1** | Project setup & Streamlit UI | ✅ Complete |
| **2** | Groq API — Company Overview | ✅ Complete |
| **3** | Financial health & competitive analysis | 🔜 Planned |
| **4** | RAG pipeline & vector database | 🔜 Planned |
| **5** | PDF report export | 🔜 Planned |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| UI Framework | [Streamlit](https://streamlit.io) |
| AI Provider | [Groq](https://console.groq.com) |
| LLM Model | LLaMA 3.3 70B Versatile |
| AI SDK | `groq` Python SDK |
| Language | Python 3.10+ |
| Env Management | `python-dotenv` |
| Styling | Custom CSS (dark gradient theme) |

---

## 📄 License

This project is created for internship assessment purposes.

---

*Built with ❤️ using Streamlit & Groq · InsightAI Phase 2*
