# Auditly

Agentic AI system for transaction anomaly detection and audit reporting, built with LangGraph, Python and Streamlit.

Auditly takes a bank transaction CSV and runs it through a multi-step LangGraph pipeline: it parses and normalises the data, categorises each transaction, flags anomalies, and generates a plain-language audit report. An interactive dashboard lets reviewers explore spending, inspect flagged items and ask follow-up questions.

**Live demo:** <add-your-streamlit-link-here>

![Dashboard screenshot](docs/dashboard.png)

<!-- Add a screenshot at docs/dashboard.png, or delete the line above. -->

---

## Problem

Reviewing transaction data by hand is slow and error-prone. Fixed rules catch known patterns but miss unusual ones, and a flag with no explanation is hard to act on. Internal audit and finance teams need a faster first pass that finds irregular transactions and explains why they were flagged.

## Solution

Auditly coordinates several steps as a LangGraph state machine:

1. Ingest and normalise CSV statements from different banks
2. Categorise transactions (rules first, LLM fallback for low-confidence cases)
3. Detect anomalies statistically
4. Analyse results, looping back for deeper review when many anomalies are found
5. Generate a natural-language report with an LLM

Every node's output is logged and shown in the UI, so the reasoning is transparent.

## Pipeline

```mermaid
flowchart TD
    A[ingest_csv] --> B[categorise]
    B --> C[detect_anomalies]
    C --> D[analyse]
    D -- "anomalies > 5" --> B
    D --> E[generate_report]
    E --> F([END])
```

## Features

| Feature | Implementation |
|---|---|
| Multi-step reasoning | 5-node LangGraph pipeline |
| Tool use | 5 LangChain `@tool` functions (parse, categorise, detect, summarise, recommend) |
| Conditional re-analysis | `should_reanalyse` edge loops back when the anomaly count exceeds 5 |
| Hybrid categoriser | Rule-based first; escalates to the LLM when confidence < 0.7 |
| Anomaly detection | Z-score and IQR methods |
| Self-correction | CSV parser retries with BOM-stripped content on failure |
| Follow-up Q&A | ReAct loop on the report tab |
| Reasoning transparency | Node-by-node log visible in the UI |
| Dashboard | KPI cards, donut and bar charts, merchant treemap, severity-coded anomaly table |

### Supported CSV formats

The parser auto-detects columns for CBA, ANZ, Westpac and NAB statements, plus any generic format with a date, a description and an amount (or debit/credit) column.

## Architecture

```
Auditly/
├── app.py                    # Streamlit dashboard (4 tabs)
├── agent/
│   ├── graph.py              # LangGraph StateGraph
│   ├── state.py              # AgentState TypedDict
│   ├── nodes.py              # Pipeline node functions
│   └── tools.py              # LangChain @tool definitions
├── core/
│   ├── csv_parser.py         # CSV ingestion and normalisation
│   ├── categoriser.py        # Rule-based + LLM hybrid categoriser
│   ├── anomaly_detector.py   # Z-score + IQR anomaly detection
│   └── report_generator.py   # Natural-language report builder
├── ui/
│   ├── components.py         # Reusable Streamlit components
│   └── charts.py             # Plotly chart builders
├── data/
│   └── sample_transactions.csv
├── requirements.txt
└── .env                      # Not committed; holds your API key
```

## Tech stack

Python, LangGraph, LangChain, Gemini API, pandas, Plotly, Streamlit

## Getting started

### 1. Clone and install

```bash
git clone https://github.com/PragyaSingh1707522/Auditly.git
cd Auditly
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Add your API key

Create a `.env` file in the project root:

```
GEMINI_API_KEY=your_key_here
```

You can get a free key from [Google AI Studio](https://aistudio.google.com). Never commit this file.

### 3. Run

```bash
streamlit run app.py
```

Open http://localhost:8501, click **Load Sample CSV**, then **Run Agent**.

## Usage

1. **Upload & Process:** drag in a CSV or load the sample, then run the agent
2. **Spending Overview:** KPI cards, category breakdown and merchant treemap
3. **Anomaly Report:** flagged transactions with severity badges; click *Explain* for an AI analysis
4. **AI Report:** the full generated report, plus follow-up questions through a ReAct loop

## Deployment

The app can be hosted free on [Streamlit Community Cloud](https://share.streamlit.io):

1. Push the repo to GitHub
2. Create a new app, select this repo and set the main file to `app.py`
3. Under **Advanced settings → Secrets**, add `GEMINI_API_KEY = "your_key_here"`
4. Deploy

## Data note

The repository contains only sample data. Do not upload real bank statements to a public deployment.

## Extensions and roadmap

Tick these off as you build them, and delete any you do not plan to do.

- [ ] Isolation Forest detector alongside Z-score and IQR
- [ ] Audit rule checks: duplicate payments, round-number transactions, unusual timing, Benford's law
- [ ] Indian bank CSV formats (SBI, HDFC, ICICI) and ₹ formatting
- [ ] Natural-language "ask your data" interface (read-only text-to-SQL)
- [ ] Evaluation script reporting precision, recall and F1 on injected anomalies
- [ ] Unit tests with pytest
- [ ] Sidebar filters and CSV export of flagged transactions



## Author

**Pragya Singh**
[GitHub](https://github.com/PragyaSingh1707522)
