## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool
from crewai_tools import SerperDevTool
from pypdf import PdfReader

## Creating search tool
search_tool = SerperDevTool()

## Creating custom pdf reader tool
@tool("Read Financial Document")
def read_financial_document(file_path: str = 'data/TSLA-Q2-2025-Update') -> str:
    """Read and extract text content from a PDF financial document.

    Args:
        file_path (str): Path to the PDF file. Defaults to 'data/TSLA-Q2-2025-Update'.

    Returns:
        str: Full text content of the financial document.
    """
    if not os.path.exists(file_path):
        return f"Error: File not found at path '{file_path}'"

    reader = PdfReader(file_path)
    full_report = ""
    for page in reader.pages:
        content = page.extract_text() or ""

        # Remove extra whitespaces and format properly
        while "\n\n" in content:
            content = content.replace("\n\n", "\n")

        full_report += content + "\n"

    return full_report