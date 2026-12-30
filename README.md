FileSure AI Company Search
A Python-based company search application designed to provide accurate, efficient, and reliable company information retrieval through a user-friendly interface.

The application helps users discover company records even when their queries contain spelling errors, abbreviations, incomplete names, or former company names. It uses the supplied dataset of 600 fictional Indian companies.

Features:
- Search by registered company name, former company name, or company number.
- Find relevant results despite common spelling mistakes, inconsistent capitalization, and legal-name abbreviations.
- Rank exact matches ahead of approximate matches.
- Filter records by state and company status.
- Sort results by relevance, company name, or incorporation date.
- Distinguish companies with similar names using their unique company numbers, incorporation dates, status, and paid-up capital.
- Handle empty searches, invalid input, long queries, and unmatched searches gracefully.
- Browse results with pagination and accessible Streamlit controls.
- 
Technology Stack:
Technology	Purpose
Python	Search logic, data processing, and application development
Streamlit	Interactive web application
CSV	Source data
Python standard library	Text normalization, edit-distance matching, and automated testing

System Architecture:
```mermaid
flowchart TD
    A[User query and filters] --> B[Streamlit application]
    D[600 company records in CSV] --> E[Load and normalize company records]
    B --> C[Query validation and normalization]
    C --> F[Search engine]
    E --> F
    F --> G[Exact, partial and typo-tolerant matching]
    G --> H[Relevance ranking and sorting]
    H --> I[Paginated company results]
```
The application separates presentation from retrieval logic. The Streamlit layer handles input, filters, result presentation, and session state, while the reusable search engine independently processes queries and returns ranked company records. Normalized company data is cached to avoid rebuilding the search index on each interaction.

How the Search Works:
1. Normalize the query: Standardize capitalization, punctuation, whitespace, and common legal-name abbreviations.
2. Identify the search type: Distinguish company-number queries from company-name queries.
3. Retrieve candidates: Compare the query with registered names, former names, or company numbers.
4. Match imperfect queries: Use token-based similarity and optimal string alignment edit distance to tolerate character substitutions, additions, deletions, and adjacent transpositions.
5. Rank and filter: Prioritize stronger matches, apply requested state and status filters, and retain separate records for companies that share a name.
6. Display results: Present the matching details and identify former-name or approximate matches where applicable.

Project Structure:
FileSure-AI-Company-Search/
├── app.py
├── search.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── companies.csv
└── tests/
    └── test_search.py
    
File	Responsibility
app.py	Streamlit interface, filters, sorting, and pagination
search.py	Query normalization, entity matching, ranking, and filtering
data/companies.csv	Original FileSure sample dataset
tests/test_search.py	Automated retrieval regression tests
requirements.txt	Application dependencies

Getting Started
Prerequisites
- Python 3.10 or higher
- pip
- 
Installation
git clone https://github.com/HarshithaBollineni1701/FileSure-AI-Company-Search.git
cd FileSure-AI-Company-Search
python -m venv venv

Activate the environment:
# Windows PowerShell
.\venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate
Install the dependencies and start the app:
pip install -r requirements.txt
streamlit run app.py

Open the application at http://localhost:8501.

Testing:
Run the automated test suite:
python -m unittest discover -s tests -v
The suite includes 11 tests covering dataset completeness, all 600 exact company numbers, all 90 former-name records, misspelled names and identifiers, duplicate company names, combined filters, and invalid inputs. All 11 passed during local development.

Design Decisions and Limitations:
For a dataset of 600 records, an explainable in-memory retrieval approach avoids the unnecessary complexity and latency of an external search service or large language model. The ranking logic is deterministic, testable, and easy to maintain.

The current implementation is intentionally scoped to the supplied dataset. Approximate matching may not resolve every phonetic variation or arbitrary spelling error. For a larger production dataset, a dedicated indexed search engine, representative relevance benchmarks, and performance monitoring would be appropriate.

Deployment:
The application can be hosted on Streamlit Community Cloud using the public GitHub repository, the main branch, and app.py as the entry point.

Data NotiThe dataset consists of fictional company records supplied for the FileSure assignment. It is not connected to live MCA company records.
