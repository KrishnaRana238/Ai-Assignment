# Financial Document Analyzer - Debug Assignment (Fixed)

## Project Overview
A FastAPI-based system for analyzing financial documents (PDFs) using AI-powered agents. The project was intentionally buggy; all bugs have been fixed in this version.

---

## Bugs Found and How They Were Fixed

1. **Dependency Conflicts**
   - *Problem*: requirements.txt had conflicting/incompatible versions.
   - *Fix*: Cleaned up requirements.txt, removed unused/unsupported packages, ensured all dependencies install with Python 3.12.

2. **PDF Reading Errors**
   - *Problem*: Used langchain for PDF reading, which was incompatible and caused import errors.
   - *Fix*: Switched to PyPDF2 for PDF reading in tools.py, added error handling for unreadable PDFs.

3. **Agent/Task Parameter Issues**
   - *Problem*: Passed functions instead of tool instances to Agent/Task definitions, causing pydantic validation errors.
   - *Fix*: Ensured only valid tool lists or empty lists are passed to agents and tasks.

4. **Name Conflicts in main.py**
   - *Problem*: Endpoint function names conflicted with imported Task objects, causing wrong objects to be passed to crewai.
   - *Fix*: Imported Task objects with unique names (e.g., `analyze_task`) and used them in run_crew.

5. **Output Not Written**
   - *Problem*: No output was saved to the outputs folder.
   - *Fix*: Added code to write each API response to a uniquely named file in outputs/.

6. **Unhandled Exceptions**
   - *Problem*: Errors in PDF reading or LLM calls caused 500 errors with no details.
   - *Fix*: Added error handling and logging to tools.py and improved error reporting in endpoints.

7. **OpenAI API Key Error**
   - *Problem*: LLM features require an OpenAI API key, causing authentication errors if not set.
   - *Fix*: Added .env support and clear instructions for setting OPENAI_API_KEY.

---

## Setup and Usage Instructions

1. **Clone the Repository**
   ```sh
   git clone <repo-url>
   cd financial-document-analyzer-debug
   ```

2. **Create and Activate a Virtual Environment**
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```sh
   pip install -r requirements.txt
   ```

4. **Set Up OpenAI API Key**
   - Create a `.env` file in the project root:
     ```
     OPENAI_API_KEY=sk-...
     ```
   - Or export it in your shell:
     ```sh
     export OPENAI_API_KEY=sk-...
     ```

5. **Run the Server**
   ```sh
   uvicorn main:app --reload --port 8001
   ```

6. **Access the API Docs**
   - Open [http://localhost:8001/docs](http://localhost:8001/docs) in your browser.

7. **Upload and Analyze a PDF**
   - Use the `/analyze` endpoint to upload a PDF and enter a query.
   - The result will be returned in the response and saved in the `outputs/` folder.

---

## API Documentation

### POST `/analyze`
- **Description**: Analyze a financial document and get AI-powered insights.
- **Request**: Multipart form with fields:
  - `file`: PDF file to analyze
  - `query`: (optional) Analysis query string
- **Response**: JSON with analysis result and output file path

### POST `/investment-analysis`
- **Description**: Get investment recommendations from a financial document.
- **Request**: Multipart form with fields:
  - `file`: PDF file
  - `query`: (optional) Investment query
- **Response**: JSON with recommendations and output file path

### POST `/risk-assessment`
- **Description**: Assess risk in a financial document.
- **Request**: Multipart form with fields:
  - `file`: PDF file
  - `query`: (optional) Risk query
- **Response**: JSON with risk assessment and output file path

### POST `/verify-document`
- **Description**: Verify if a document is a financial report.
- **Request**: Multipart form with fields:
  - `file`: PDF file
  - `query`: (optional) Verification query
- **Response**: JSON with verification result and output file path

---

## Notes
- All outputs are saved in the `outputs/` folder with unique filenames.
- If you see an error about the OpenAI API key, set it in your `.env` file or environment.
- For local-only (non-AI) use, you would need to remove all LLM/AI code and replace with static logic.

---

## Contact
For questions or issues, please open an issue in the repository.
