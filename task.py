## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier
from tools import search_tool, read_financial_document

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description=(
        "Analyze the financial document located at '{file_path}' to answer the user's query: {query}\n\n"
        "Steps:\n"
        "1. Read the financial document using the 'Read Financial Document' tool with the provided file path\n"
        "2. Identify key financial metrics (revenue, net income, EPS, profit margins, cash flow, debt ratios)\n"
        "3. Analyze financial trends and year-over-year performance\n"
        "4. Search the internet for relevant market context and recent industry news\n"
        "5. Provide data-driven investment insights based on your analysis\n"
        "6. Cite specific numbers and ratios from the document to support your conclusions"
    ),

    expected_output="""A comprehensive financial analysis report including:
- Executive summary of key findings
- Key financial metrics and ratios with actual values from the document
- Revenue, profitability, and growth analysis
- Cash flow and balance sheet assessment
- Investment recommendations supported by data from the document
- Risk factors identified in the document
- Sources and references for any external data used""",

    agent=financial_analyst,
    tools=[read_financial_document, search_tool],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description=(
        "Based on the financial document at '{file_path}', provide a detailed investment analysis.\n\n"
        "User query: {query}\n\n"
        "Steps:\n"
        "1. Read the financial document using the 'Read Financial Document' tool\n"
        "2. Evaluate the company's financial health and growth prospects\n"
        "3. Compare key metrics against industry benchmarks\n"
        "4. Search for current market conditions and analyst consensus\n"
        "5. Provide specific, justified investment recommendations\n"
        "6. Discuss portfolio allocation implications"
    ),

    expected_output="""A detailed investment analysis report including:
- Company financial health overview with key metrics
- Valuation analysis (P/E, P/B, EV/EBITDA where applicable)
- Growth prospects and competitive positioning
- Specific investment recommendations (buy/hold/sell) with rationale
- Suggested portfolio allocation and time horizon
- Comparison with sector peers
- Sources for market data and research used""",

    agent=financial_analyst,
    tools=[read_financial_document, search_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description=(
        "Conduct a thorough risk assessment based on the financial document at '{file_path}'.\n\n"
        "User query: {query}\n\n"
        "Steps:\n"
        "1. Read the financial document using the 'Read Financial Document' tool\n"
        "2. Identify financial risks (liquidity, solvency, operational, market risks)\n"
        "3. Evaluate debt levels, coverage ratios, and cash flow adequacy\n"
        "4. Search for industry-specific risk factors and macroeconomic considerations\n"
        "5. Provide a risk rating and risk mitigation recommendations\n"
        "6. Assess regulatory and compliance risks where applicable"
    ),

    expected_output="""A comprehensive risk assessment report including:
- Overall risk rating (Low/Medium/High) with justification
- Financial risk analysis (liquidity, solvency, credit risk)
- Market and industry risk factors
- Operational and regulatory risks
- Risk mitigation strategies and recommendations
- Key risk indicators to monitor going forward
- Sources for risk data and benchmarks used""",

    agent=financial_analyst,
    tools=[read_financial_document, search_tool],
    async_execution=False,
)

    
verification = Task(
    description=(
        "Verify that the document at '{file_path}' is a valid financial document before analysis.\n\n"
        "Steps:\n"
        "1. Read the document using the 'Read Financial Document' tool\n"
        "2. Check for standard financial report sections (income statement, balance sheet, cash flow)\n"
        "3. Verify the document contains numerical financial data\n"
        "4. Confirm the document is not corrupted or unreadable\n"
        "5. Report the document type and key sections found"
    ),

    expected_output="""A document verification report including:
- Document validity status (Valid/Invalid financial document)
- Document type identified (annual report, quarterly filing, earnings update, etc.)
- Key financial sections found in the document
- Data integrity assessment
- Any issues or warnings about the document""",

    agent=verifier,
    tools=[read_financial_document],
    async_execution=False
)