## Importing libraries and files


import os
from dotenv import load_dotenv
load_dotenv()
import PyPDF2

## Creating custom pdf reader tool
class FinancialDocumentTool:
    @staticmethod
    def read_data_tool(path='data/sample.pdf'):
        """Tool to read data from a pdf file from a path

        Args:
            path (str, optional): Path of the pdf file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full Financial Document file or error message
        """
        import traceback
        full_report = ""
        try:
            with open(path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    content = page.extract_text()
                    if content:
                        # Remove extra whitespaces and format properly
                        while "\n\n" in content:
                            content = content.replace("\n\n", "\n")
                        full_report += content + "\n"
            if not full_report:
                return "[ERROR] No text could be extracted from the PDF. The file may be scanned or empty."
            return full_report
        except Exception as e:
            error_msg = f"[ERROR] Failed to read PDF: {e}\n{traceback.format_exc()}"
            print(error_msg)
            return error_msg

## Creating Investment Analysis Tool
    @staticmethod
    def analyze_investment_tool(financial_document_data):
        # Process and analyze the financial document data
        processed_data = financial_document_data
        
        # Clean up the data format
        processed_data = processed_data.replace("  ", " ")
                
        # TODO: Implement investment analysis logic here
        return "Investment analysis functionality to be implemented"

## Creating Risk Assessment Tool
    @staticmethod
    def create_risk_assessment_tool(financial_document_data):
        # TODO: Implement risk assessment logic here
        return "Risk assessment functionality to be implemented"