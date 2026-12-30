# FileSure — AI Company Search

A Python-based company entity retrieval application using the provided 600 fictional company records. Built with Streamlit's native components (no HTML/CSS).

## Run

Python 3.10+:
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Architecture

- `app.py`: Streamlit interface, filters, pagination and results.
- `search.py`: reusable retrieval engine with text normalization, precomputed name index, exact/partial matches and edit-distance fuzzy ranking.
- `data/companies.csv`: original fictional dataset.
- `requirements.txt`: dependencies.
- `tests/test_search.py`: offline regression tests.

The search engine normalizes case, punctuation and legal suffixes, then prioritizes exact identifiers and names. Approximate name matching uses Damerau-style optimal string alignment distance and token coverage; every meaningful query word must match. Current and former names are indexed separately; repeated registered names remain separate records. State and status are independent exact filters. The system shows incorporation date, company number, paid-up capital and previous name.

This is an explainable information-retrieval solution, not an LLM or trained ML model. An LLM, vector database or backend service is unnecessary for 600 short company records. A larger production dataset would warrant evaluating indexed retrieval and relevance metrics against real search logs.

## Test
```bash
python -m unittest discover -s tests -v
```

## Deploy
Push this folder to a public GitHub repository, open Streamlit Community Cloud, choose the repository and branch, and use `app.py` as the entry point. Verify the public link in an incognito browser. This package is not yet deployed.

