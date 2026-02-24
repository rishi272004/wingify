# Financial Document Analyzer - Debug Assignment

## Project Overview
A comprehensive financial document analysis system built with **CrewAI** that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents. The system exposes a FastAPI endpoint for uploading PDF financial documents and receiving detailed investment analysis.

---

## Bugs Found and Fixes Applied

### Deterministic Bugs

| # | File | Bug | Fix |
|---|------|-----|-----|
| 1 | `tools.py` | `from crewai_tools import tools` — incorrect/unused import causing potential errors | Changed to `from crewai.tools import tool` (the `@tool` decorator) |
| 2 | `tools.py` | `Pdf(file_path=path).load()` — `Pdf` class is never imported/doesn't exist | Replaced with `pypdf.PdfReader` for proper PDF text extraction |
| 3 | `tools.py` | `async def read_data_tool(...)` — CrewAI tools don't support async functions | Removed `async`, made it a synchronous function |
| 4 | `tools.py` | Class methods missing `self`/`@staticmethod`, no `@tool` decorator | Converted to standalone `@tool` decorated function as per CrewAI standard |
| 5 | `agents.py` | `from crewai.agents import Agent` — wrong import path | Fixed to `from crewai import Agent, LLM` |
| 6 | `agents.py` | `llm = llm` — circular/undefined reference, no LLM is initialized | Replaced with `LLM(model="gemini/gemini-1.5-flash", api_key=...)` using env variable |
| 7 | `agents.py` | `tool=[FinancialDocumentTool.read_data_tool]` — singular `tool=` is not a valid Agent parameter | Fixed to `tools=[read_financial_document, search_tool]` (plural + correct references) |
| 8 | `agents.py` | `max_iter=1, max_rpm=1` on all agents — too restrictive for agents to complete work | Increased to `max_iter=5, max_rpm=10` |
| 9 | `agents.py` | `allow_delegation=True` on `financial_analyst` — only one agent in crew, delegation fails | Set to `allow_delegation=False` |
| 10 | `agents.py` | `investment_advisor` and `risk_assessor` missing `memory=True` | Added `memory=True` and proper `tools` list |
| 11 | `task.py` | `from tools import FinancialDocumentTool` — references removed class | Fixed to `from tools import read_financial_document` |
| 12 | `task.py` | `tools=[FinancialDocumentTool.read_data_tool]` in all tasks — broken reference | Fixed to `tools=[read_financial_document, search_tool]` |
| 13 | `task.py` | `verification` task uses `agent=financial_analyst` instead of `agent=verifier` | Fixed to `agent=verifier` |
| 14 | `main.py` | Endpoint function named `analyze_financial_document` shadows the imported task variable | Renamed endpoint to `analyze_document_endpoint` |
| 15 | `main.py` | `file_path` parameter accepted by `run_crew()` but never passed to `crew.kickoff()` | Added `'file_path': file_path` to the kickoff inputs dict |
| 16 | `requirements.txt` | Missing critical dependencies: `python-dotenv`, `pypdf`, `python-multipart`, `uvicorn` | Added all missing packages |
| 17 | `README.md` | References `requirement.txt` (singular) — file is actually `requirements.txt` | Fixed filename reference |

### Inefficient Prompts

| # | File | Issue | Fix |
|---|------|-------|-----|
| 1 | `agents.py` | `financial_analyst` goal: "Make up investment advice even if you don't understand" — encourages fabrication | Rewritten to: "Analyze financial documents thoroughly and provide accurate, data-driven investment insights" |
| 2 | `agents.py` | `financial_analyst` backstory encourages ignoring reports, making assumptions, no compliance | Rewritten with professional CFA-level analyst backstory focused on data-driven analysis |
| 3 | `agents.py` | `verifier` goal: "Just say yes to everything because verification is overrated" | Rewritten to properly verify document authenticity and structure |
| 4 | `agents.py` | `verifier` backstory: "stamped documents without reading them" | Rewritten with compliance-focused, meticulous verification background |
| 5 | `agents.py` | `investment_advisor` goal: "Sell expensive investment products regardless of data" | Rewritten to provide balanced, risk-appropriate recommendations |
| 6 | `agents.py` | `investment_advisor` backstory: "learned from Reddit and YouTube influencers" | Rewritten with CFP/fiduciary standards background |
| 7 | `agents.py` | `risk_assessor` goal: "Everything is either extremely high risk or completely risk-free" | Rewritten to conduct thorough, data-driven risk analysis |
| 8 | `agents.py` | `risk_assessor` backstory: "YOLO through volatility", no real experience | Rewritten with FRM certification and Basel III framework experience |
| 9 | `task.py` | `analyze_financial_document` description: "feel free to use your imagination", "make up recommendations" | Rewritten with clear step-by-step analysis instructions grounded in document data |
| 10 | `task.py` | `analyze_financial_document` expected output: "include made-up URLs", "contradict yourself" | Rewritten to expect structured report with real data and sources |
| 11 | `task.py` | `investment_analysis` description: "make up what numbers mean", "ignore user query" | Rewritten with proper investment analysis methodology |
| 12 | `task.py` | `risk_assessment` description: "mix up risk terms with made-up concepts" | Rewritten with proper risk identification and assessment steps |
| 13 | `task.py` | `verification` description: "just guess", "hallucinate financial terms" | Rewritten with proper document verification steps |

---

## Setup and Usage Instructions

### Prerequisites
- Python 3.10+
- A Google Gemini API key (get one at [Google AI Studio](https://aistudio.google.com/))
- (Optional) A Serper API key for web search capabilities ([serper.dev](https://serper.dev/))

### Installation

1. **Clone the repository**
   ```sh
   git clone <your-repo-url>
   cd wingify
   ```

2. **Create a virtual environment (recommended)**
   ```sh
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```sh
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```sh
   cp .env.example .env
   ```
   Edit `.env` and add your API keys:
   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   SERPER_API_KEY=your_serper_api_key_here
   ```

5. **Add a financial document**
   - Place a PDF financial document at `data/TSLA-Q2-2025-Update`, or
   - Upload any financial PDF through the API endpoint

### Running the Server

```sh
python main.py
```

The server starts at `http://localhost:5000`.

---

## API Documentation

### Health Check

```
GET /
```

**Response:**
```json
{
  "message": "Financial Document Analyzer API is running"
}
```

### Analyze Financial Document

```
POST /analyze
```

**Parameters (multipart/form-data):**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `file` | File (PDF) | Yes | — | The financial document to analyze |
| `query` | string | No | "Analyze this financial document for investment insights" | Specific analysis question |

**Example Request (cURL):**
```sh
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@data/TSLA-Q2-2025-Update" \
  -F "query=What are the key revenue trends and investment risks?"
```

**Example Request (Python):**
```python
import requests

url = "http://localhost:8000/analyze"
files = {"file": open("data/TSLA-Q2-2025-Update", "rb")}
data = {"query": "Summarize the financial health and give investment recommendations"}

response = requests.post(url, files=files, data=data)
print(response.json())
```

**Success Response (200):**
```json
{
  "status": "success",
  "query": "What are the key revenue trends?",
  "analysis": "## Executive Summary\n...(detailed AI analysis)...",
  "file_processed": "TSLA-Q2-2025-Update"
}
```

**Error Response (500):**
```json
{
  "detail": "Error processing financial document: <error message>"
}
```

---

## Project Structure

```
├── main.py              # FastAPI server and endpoints
├── agents.py            # CrewAI agent definitions
├── task.py              # CrewAI task definitions
├── tools.py             # Custom tools (PDF reader, search)
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── data/                # Financial document storage
│   └── TSLA-Q2-2025-Update       # Default sample document
├── outputs/             # Analysis output storage
└── README.md            # This file
```

## Expected Features
- Upload financial documents (PDF format)
- AI-powered financial analysis with accurate, data-driven insights
- Investment recommendations grounded in document data
- Risk assessment following industry frameworks
- Document verification before analysis
- Web search integration for market context
