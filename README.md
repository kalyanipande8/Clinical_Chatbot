# Clinical Data Chatbot

This project implements a semantic search chatbot for clinical trial documents using Python (FastAPI, Sentence Transformers) and R Shiny.

## Project Structure

- `backend/`: Contains the Python code for the API and embedding model.
- `ui/`: Contains the R Shiny application.
- `data/`: Directory to store clinical trial documents (text files).

## Setup and Running

### Prerequisites

- Python 3.8+
- R and RStudio (or R command line)

### 1. Backend Setup

1.  Navigate to the project root.
2.  Install Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Start the FastAPI server:
    ```bash
    uvicorn backend.main:app --reload
    ```
    The API will be available at `http://127.0.0.1:8000`.

### 2. Frontend Setup (R Shiny)

1.  Open `ui/app.R` in RStudio or run it from the terminal.
2.  Ensure you have the required R packages installed:
    ```R
    install.packages(c("shiny", "httr", "jsonlite"))
    ```
3.  Run the app:
    ```R
    library(shiny)
    runApp("ui/app.R")
    ```

## Usage

1.  Enter a query in the Shiny app (e.g., "side effects of Drug X").
2.  Adjust the number of results if needed.
3.  Click "Search" to retrieve semantically similar documents from the backend.
