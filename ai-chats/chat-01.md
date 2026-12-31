# Smart Search Guide

**User:** Anonymous  
**Created:** 12/30/2026 19:17:26  
**Updated:** 12/30/2026 19:40:32  
**Exported:** 12/30/2026 19:41:34  
**Link:** [https://chatgpt.com/c/6b350b6e-4390-83ec-8fd8-704f2d082ffb](https://chatgpt.com/c/6b350b6e-4390-83ec-8fd8-704f2d082ffb)  

## Prompt:
30/12/2026, 19:17:37

Hi, I have been given a project to build a Smart Company Search application using a CSV file containing around 600 companies.

The goal is to create a search feature that can find a company even if the user doesn't type its exact name. I will attach the excel file of data for reference.

I want to build this project using Python with a clean and professional dashboard. Can you help me understand the project requirements and guide me through building it step by step? Please explain the code and concepts in simple terms so I can understand what I'm doing.

[Attachment: companies(1).csv]

## Response:
30/12/2026, 19:17:44 · gpt-6-2

> **Inspected company dataset structure and quality**
>
> 
>
> **Inspecting company dataset structure and quality**
>
>
> **Worked**
>
> 
>
> Worked for 13s

Hi\! We can build this project step by step using Python, with a professional dashboard and an intelligent company search engine. I'll explain what each piece of code does, why we need it, and how to test it before moving to the next step.

# Smart Company Search Application

## 1\. Understanding the project

A traditional search engine relies on matching text. However, your application needs to identify companies even when users enter incorrect spellings, partial names, or variations of company names.

For example\:

| User searches for | Expected company |
|--------|--------|
| Tatta Motors | Tata Motors Limited |
| Infosys | Infosys Limited |
| Reliance Ind | Reliance Industries Limited |
| Wipro Ltd | Wipro Limited |
| Micro soft | Microsoft Corporation |
| HDFC Bnk | HDFC Bank Limited |

These are illustrative examples of the expected search behaviour.

This technique is known as **fuzzy string matching**\.

Since your dataset contains only around 600 companies, you do not need to train a machine learning model, use an LLM API, or introduce a complicated database. A lightweight fuzzy search algorithm should be sufficient for the initial version.

## 2\. Understanding your uploaded dataset

I inspected your `companies(1).csv` file. Here is what it actually contains.

Total companies

# 600

Data columns

# 7

Duplicate rows

# 0

Companies with old names

# 90

| Column | Purpose |
|--------|--------|
| `company_number` | Company identification number |
| `name` | Current company name |
| `old_name` | Previous company name |
| `state` | Registered state |
| `incorporated` | Incorporation date |
| `status` | Company status |
| `paid_up_capital_inr` | Paid-up capital in rupees |

There are 510 empty values in the `old_name` column. All other columns have complete values.

An important feature we should implement is searching by previous company names.

For example, from your actual dataset\:

| Search input | Expected result |
|--------|--------|
| Chandika Textils | Chandika Textiles Private Limited |
| Everline Foods Pvt Ltd | Quillon Agro India Private Limited |
| Bluepeak Infra | Bluepeak Infra India Limited |
| Parvatiya Trading | Parvatiya Trading Private Limited |

## 3\. Project requirements

These are my proposed requirements based on your description and dataset. If your assignment has a separate requirements document, we should check it before finalizing the features.

| Feature | Priority |
|--------|--------|
| Exact name search | Essential |
| Spelling mistake detection | Essential |
| Partial name search | Essential |
| Case-insensitive search | Essential |
| Previous company name search | High |
| Pvt Ltd / Private Limited normalization | High |
| Match score | High |
| Results ranked by relevance | High |
| State and status filters | Recommended |
| Company number search | Recommended |
| Download search results | Optional |
| Professional dashboard | Essential |

## 4\. Technology stack

We will keep the technology stack simple.

| Technology | Purpose |
|--------|--------|
| Python | Main programming language |
| Pandas | Reading and processing CSV data |
| RapidFuzz | Intelligent text matching |
| Streamlit | Interactive web dashboard |
| Regex | Cleaning and normalizing company names |
| Pytest | Testing search accuracy |
| GitHub | Source code management |
| Streamlit Community Cloud | Deployment option |

**Why Streamlit instead of React and FastAPI?** Streamlit allows us to build the frontend and search logic entirely in Python. For a 600-company dataset, a separate frontend and backend would introduce unnecessary complexity unless your assignment specifically requires them.

## 5\. Application architecture

## 6\. Proposed dashboard design

Our final application can look similar to this interactive mockup. This is a design preview, not the completed Python application.

## Smart Company Search

Intelligent company discovery

---

Companies

# 600

Historical names

# 90

Data source

# CSV

Search company

[Input placeholder: Enter a company name] (Current value unavailable.)

[Search]

StateCurrent selection unavailable.

Status

- All statuses
- Active
- Strike Off
Current selection unavailable.

---

**Search results (\)**

Interactive demonstration using four actual records from your CSV and a simplified matching algorithm. The finished application will search all 600 records.

## 7\. Complete development roadmap

1. **Environment setup**
   
   Install Python libraries and create the project folder.
2. **Data loading and analysis**
   
   Read the CSV, handle missing values and validate the dataset.
3. **Text preprocessing**
   
   Normalize company names and common abbreviations.
4. **Smart search engine**
   
   Implement exact, partial, fuzzy and previous-name matching.
5. **Ranking algorithm**
   
   Calculate similarity scores and prioritize relevant companies.
6. **Dashboard development**
   
   Build the search bar, result cards, filters and statistics.
7. **Testing**
   
   Test misspellings, empty queries, abbreviations and unrelated searches.
8. **Documentation and deployment**
   
   Prepare the README, requirements file, GitHub repository and live application.

---

# Step 1: Project setup

We will start with the environment setup rather than writing the entire application at once.

### 1.1 Create the project folder

Open VS Code and create a folder named\:

```text
smart-company-search
```

Our eventual project structure will be\:

**smart-company-search/**

data/

companies.csv

tests/

test\_search.py

| File | Responsibility |
|--------|--------|
| `app.py` | Dashboard interface |
| `search_engine.py` | Company matching and ranking |
| `preprocessing.py` | Data cleaning |
| `companies.csv` | Original company data |
| `test_search.py` | Automated tests |
| `requirements.txt` | Required Python libraries |
| `README.md` | Project documentation |
| `.gitignore` | Files excluded from GitHub |

### 1.2 Check Python installation

Open the VS Code terminal using ``` Ctrl + ``  ```\.

Run\:

```bash
python --version
```

Python 3.11 or 3.12 is a suitable choice for this project.

### 1.3 Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell\:

```powershell
.\venv\Scripts\Activate.ps1
```

**What is a virtual environment?**

It is an isolated Python environment that keeps the libraries required for this project separate from your other projects.

### 1.4 Install the required libraries

```bash
python -m pip install pandas streamlit rapidfuzz pytest
```

Explanation\:

- `pandas` - handles CSV data.
- `streamlit` - creates the web application.
- `rapidfuzz` - compares similar company names.
- `pytest` - checks whether our search engine works correctly.

### 1.5 Add your dataset

Create a folder named `data` inside the project folder.

Copy your uploaded `companies(1).csv` into that folder and rename it to `companies.csv`\.

### 1.6 Create your first Python file

Create `app.py` in the main project folder and add the following code.

```python

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Smart Company Search",
    page_icon="🔍",
    layout="wide"
)

st.title("Smart Company Search")
st.write("Find companies quickly and accurately.")

df = pd.read_csv("data/companies.csv")

st.metric("Total Companies", len(df))

st.subheader("Company Dataset")
st.dataframe(df, use_container_width=True)
```

### Understanding the code

| Code | Explanation |
|--------|--------|
| `import pandas as pd` | Imports the data processing library |
| `import streamlit as st` | Imports the dashboard library |
| `st.set_page_config()` | Configures the webpage |
| `st.title()` | Displays the main heading |
| `pd.read_csv()` | Reads your CSV file |
| `len(df)` | Counts the company records |
| `st.metric()` | Displays a numerical statistic |
| `st.dataframe()` | Displays an interactive data table |

### 1.7 Run the application

In the terminal, run\:

```bash
python -m streamlit run app.py
```

Your application should open in your browser at\:

[localhost](http://localhost:8501/?utm_source=chatgpt.com)

### Step 1 completion checklist

**Setup progress**

/

[Continue to Step 2]

At this stage, we are only establishing the application foundation. The intelligent search functionality is not implemented yet, and the code has not been tested on your computer.

Complete Step 1 and tell me **"Done"**\. If you encounter an error, share the terminal output or a screenshot, and we will fix it before proceeding.

## Prompt:
30/12/2026, 19:19:16

done

## Response:
30/12/2026, 19:19:23 · gpt-6-2

> **Inspected dataset structure and quality**
>
> 
>
> **Inspecting Dataset Structure and Quality**
>
>
> **Worked**
>
> 
>
> Worked for 13s

# Step 2: Data Cleaning and Preprocessing

Now that your basic Streamlit dashboard is running, we need to prepare the company data for intelligent searching.

## 2.1 Why is preprocessing necessary?

Computers treat differently formatted strings as different values, even when they represent the same company.

| Original name | Normalized name |
|--------|--------|
| Tata Motors LIMITED | tata motors limited |
| TATA Motors Ltd. | tata motors limited |
| Infosys Pvt. Ltd. | infosys private limited |
| INFOSYS PRIVATE LIMITED | infosys private limited |

Preprocessing helps us handle\:

- Uppercase and lowercase letters.
- Unnecessary spaces and punctuation.
- Company abbreviations such as `Pvt` and `Ltd`\.
- Missing previous company names.

However, preprocessing alone cannot correct spelling mistakes. We will implement that using RapidFuzz in Step 3.

## 2.2 Analyse the CSV data

I checked your uploaded CSV again. These are the verified results\:

| Data quality check | Result |
|--------|--------|
| Total records | 600 |
| Total columns | 7 |
| Duplicate rows | 0 |
| Missing previous names | 510 |
| Available previous names | 90 |
| Missing current names | 0 |

We should not delete the 510 records with missing previous names. These companies still have valid current names and must remain searchable.

## 2.3 Create `preprocessing.py`

Inside your main project folder, create a new Python file called `preprocessing.py`\.

Your current folder structure should look like this\:

**smart-company-search/**

venv/

data/

companies.csv

app.py

**preprocessing.py** (New)

Paste the following code into `preprocessing.py`\.

```python

import pandas as pd
import re
from pathlib import Path

def normalize_name(name):
    # Handle missing values
    if pd.isna(name):
        return ""

    # Convert to lowercase
    name = str(name).lower()

    # Remove punctuation
    name = re.sub(r"[^\w\s]", " ", name)

    # Expand common abbreviations
    name = re.sub(r"\bpvt\b", "private", name)
    name = re.sub(r"\bltd\b", "limited", name)
    name = re.sub(r"\bco\b", "company", name)
    name = re.sub(r"\bcorp\b", "corporation", name)

    # Remove extra spaces
    name = re.sub(r"\s+", " ", name).strip()

    return name

def load_data():
    # Locate the CSV file
    file_path = Path(__file__).parent / "data" / "companies.csv"

    # Read the dataset
    df = pd.read_csv(file_path)

    # Remove duplicate rows
    df = df.drop_duplicates().copy()

    # Handle missing previous company names
    df["old_name"] = df["old_name"].fillna("")

    # Create normalized search columns
    df["normalized_name"] = df["name"].apply(normalize_name)

    df["normalized_old_name"] = df["old_name"].apply(
        normalize_name
    )

    return df
```

## 2.4 Understand the code

### A. Regular expressions (Regex)

```python
import re
```

Regex helps us identify and replace specific text patterns.

For example\:

```python
re.sub(r"[^\w\s]", " ", name)
```

This replaces punctuation with spaces.

| Input | Output |
|--------|--------|
| `ABC-Tech Ltd.` | `ABC Tech Ltd ` |
| `Global, Industries` | `Global  Industries` |

### B. Handling missing values

```python
df["old_name"] = df["old_name"].fillna("")
```

Pandas represents missing values as `NaN`\. We replace missing previous names with empty strings so that the search engine can process them safely.

### C. Expanding abbreviations

```python
name = re.sub(r"\bpvt\b", "private", name)
name = re.sub(r"\bltd\b", "limited", name)
```

The `\b` represents a word boundary. It ensures that we replace complete words rather than accidentally modifying parts of other words.

| Input | Output |
|--------|--------|
| `ABC Pvt Ltd` | `abc private limited` |
| `Global Tech Ltd.` | `global tech limited` |

### D. Creating normalized columns

```python
df["normalized_name"] = df["name"].apply(normalize_name)
```

The `apply()` function runs our normalization function on every company name in the dataset.

We preserve the original company names for display and use the normalized names internally for searching.

## 2.5 Try the normalization logic

You can experiment with the preprocessing logic below before running the Python code.

## Text normalization tester

Enter any company name

[Input value unavailable]

Normalized output

[Example 1] [Example 2]

[Copy]

This is an interactive demonstration of the normalization logic.

## 2.6 Update `app.py`

Replace your existing `app.py` code with the following\:

```python

import streamlit as st
from preprocessing import load_data

st.set_page_config(
    page_title="Smart Company Search",
    page_icon="🔍",
    layout="wide"
)

st.title("Smart Company Search")
st.write("Find companies quickly and accurately.")

@st.cache_data
def get_data():
    return load_data()

df = get_data()

# Dashboard statistics
col1, col2, col3 = st.columns(3)

col1.metric("Total Companies", len(df))

col2.metric(
    "Active Companies",
    int((df["status"] == "Active").sum())
)

col3.metric(
    "Historical Names",
    int((df["old_name"] != "").sum())
)

st.divider()

# Display original company information
st.subheader("Company Dataset")

display_columns = [
    "company_number",
    "name",
    "old_name",
    "state",
    "incorporated",
    "status",
    "paid_up_capital_inr"
]

st.dataframe(
    df[display_columns],
    use_container_width=True,
    hide_index=True
)

# Temporary section for testing preprocessing
with st.expander("View Preprocessed Data"):
    st.dataframe(
        df[
            [
                "name",
                "normalized_name",
                "old_name",
                "normalized_old_name"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )
```

### New Streamlit concepts

| Function | Purpose |
|--------|--------|
| `@st.cache_data` | Reuses loaded data to avoid repeatedly reading the CSV |
| `st.columns(3)` | Creates three side-by-side dashboard sections |
| `st.divider()` | Adds a horizontal separator |
| `st.expander()` | Creates an expandable section |
| `hide_index=True` | Hides unnecessary row numbers |

## 2.7 Run the application

Save both Python files and run\:

```bash
python -m streamlit run app.py
```

Open [localhost](http://localhost:8501/?utm_source=chatgpt.com)\.

## 2.8 Expected output

Your dashboard should display a layout similar to this\:

# Smart Company Search

Find companies quickly and accurately.

Total Companies

# 600

Active Companies

## Calculated

Historical Names

# 90

---

**Company Dataset**

| Name | State | Status |
|--------|--------|--------|
| Chandika Textiles Private Limited | Uttar Pradesh | Strike Off |
| Bluepeak Infra India Limited | Rajasthan | Active |

**View Preprocessed Data**

| Original name | Normalized name |
|--------|--------|
| Chandika Textiles Private Limited | chandika textiles private limited |
| Bluepeak Infra India Limited | bluepeak infra india limited |

Dashboard preview using verified sample records from your CSV.

## Project progress

**Before proceeding\:** Verify that the dashboard displays 600 companies, 90 historical names, and the normalized columns inside the expandable section.

I have chosen to preserve company suffixes such as `private limited` during preprocessing because they may help distinguish similar registered companies. We can reduce their influence during search ranking later. The code still needs to be tested in your local environment.

Once this works, reply **"Done"**\.

In **Step 3**, we will build the actual intelligent search engine using RapidFuzz, including spelling correction, partial matching, historical name matching and similarity scores.

## Prompt:
30/12/2026, 19:21:36

The data preprocessing step is complete. Let's move to Step 3 and build the intelligent search functionality using RapidFuzz. I want the search to handle spelling mistakes, partial company names, old company names, and similar matches. Please guide me step by step and explain how the matching and ranking work in simple terms.

## Response:
30/12/2026, 19:21:38 · gpt-6-2

# Step 3: Building the Intelligent Search Engine

Now we will implement the core functionality of your Smart Company Search application using **RapidFuzz**\.

This is the most important part of your project. A professional dashboard is useful, but the project ultimately depends on how accurately the search engine identifies companies.

## 3.1 Understanding fuzzy matching

Traditional search requires text to match exactly or contain a particular substring. Fuzzy matching calculates how similar two strings are, even when they contain spelling mistakes.

For example\:

| User input | Company name | Match type |
|--------|--------|--------|
| Chandika Textiles Private Limited | Chandika Textiles Private Limited | Exact |
| Chandika Textils | Chandika Textiles Private Limited | Fuzzy |
| Bluepeak Infra | Bluepeak Infra India Limited | Partial |
| Everline Foods Pvt Ltd | Quillon Agro India Private Limited | Historical |
| Textiles Chandika | Chandika Textiles Private Limited | Reordered words |

Our search engine will support all five scenarios.

## 3.2 Understanding RapidFuzz algorithms

RapidFuzz provides several functions to compare strings. Each function solves a different matching problem.

| Algorithm | Purpose | Example |
|--------|--------|--------|
| `fuzz.ratio()` | Overall string similarity | Textils → Textiles |
| `fuzz.partial_ratio()` | Matching part of a name | Bluepeak → Bluepeak Infra |
| `fuzz.token_sort_ratio()` | Matching reordered words | Infra Bluepeak → Bluepeak Infra |
| `fuzz.token_set_ratio()` | Matching common words | Bluepeak Infra → Bluepeak Infra India |
| `fuzz.WRatio()` | Combines several matching approaches | Handles multiple variations |

We will primarily use `WRatio()` alongside explicit exact and partial matching rules.

### Try fuzzy matching yourself

The following interactive demonstration uses simplified edit-distance similarity to explain the concept. It is not the actual RapidFuzz implementation.

User search input

[Input value unavailable]

Company name

[Input value unavailable]

---

Similarity score

# %

Character edits required

[Spelling mistake] [Exact match] [Unrelated names]

A higher similarity score generally means the strings are more alike. However, a similarity score is **not a probability that the company is correct**\.

## 3.3 How our search engine will work

## 3.4 Create `search_engine.py`

Create a new Python file inside your main project folder.

**smart-company-search/**

venv/

data/

companies.csv

app.py

preprocessing.py

**search\_engine.py**   
New file

Paste the following complete code into `search_engine.py`\.

```python

import pandas as pd
from rapidfuzz import fuzz
from preprocessing import normalize_name

def calculate_score(query, company_name):
    # Ignore empty company names
    if not query or not company_name:
        return 0.0, "No Match"

    # 1. Exact matching
    if query == company_name:
        return 100.0, "Exact Match"

    # 2. Partial matching
    if query in company_name:
        coverage = len(query) / len(company_name)
        score = 90 + (8 * coverage)
        return score, "Partial Match"

    # 3. Fuzzy matching
    score = fuzz.WRatio(query, company_name)

    return min(score, 89.0), "Fuzzy Match"

def search_companies(query, df, threshold=65, limit=10):

    # Normalize the user's search input
    query = normalize_name(query)

    result_columns = list(df.columns) + [
        "match_score",
        "match_type",
        "matched_name"
    ]

    # Ignore empty or very short searches
    if len(query) < 2:
        return pd.DataFrame(columns=result_columns)

    results = []

    # Compare query with every company
    for _, row in df.iterrows():

        # Compare with current company name
        current_score, current_type = calculate_score(
            query,
            row["normalized_name"]
        )

        # Compare with previous company name
        old_score, old_type = calculate_score(
            query,
            row["normalized_old_name"]
        )

        # Select the strongest match
        if old_score > current_score:
            best_score = old_score
            match_type = f"Historical - {old_type}"
            matched_name = row["old_name"]
        else:
            best_score = current_score
            match_type = current_type
            matched_name = row["name"]

        # Keep only relevant results
        if best_score >= threshold:
            result = row.to_dict()

            result["match_score"] = round(best_score, 2)
            result["match_type"] = match_type
            result["matched_name"] = matched_name

            results.append(result)

    # Handle searches with no results
    if not results:
        return pd.DataFrame(columns=result_columns)

    # Convert results into a DataFrame
    result_df = pd.DataFrame(results)

    # Rank results by score
    result_df = result_df.sort_values(
        by=["match_score", "name"],
        ascending=[False, True]
    )

    # Return the top matching companies
    return result_df.head(limit).reset_index(drop=True)
```

## 3.5 Understanding the search engine code

### A. Exact matching

```python
if query == company_name:
    return 100.0, "Exact Match"
```

If the normalized query is identical to the normalized company name, we assign a score of 100.

For example\:

- `BLUEPEAK INFRA INDIA LIMITED` matches `Bluepeak Infra India Limited`\.
- `Chandika Textiles Pvt Ltd` matches `Chandika Textiles Private Limited` after normalization.

Exact matches receive the highest priority.

### B. Partial matching

```python
if query in company_name:
    coverage = len(query) / len(company_name)
    score = 90 + (8 * coverage)
    return score, "Partial Match"
```

This checks whether the user's query appears inside the company name.

The coverage value measures how much of the company name the query covers.

For example, searching for `Bluepeak Infra` should generally rank a company containing that full phrase higher than searching for only `Infra`\.

We assign partial matches a score between 90 and 98, depending on coverage.

### C. Fuzzy matching

```python
score = fuzz.WRatio(query, company_name)

return min(score, 89.0), "Fuzzy Match"
```

RapidFuzz calculates similarity between the query and the company name.

It can handle examples such as\:

- `Chandika Textils` → `Chandika Textiles`
- `Bluepek Infra` → `Bluepeak Infra`

We cap fuzzy matches at 89 to ensure that exact and partial matches rank higher.

This is a deliberate ranking rule for our application, not a requirement imposed by RapidFuzz.

### D. Historical company name matching

```python
if old_score > current_score:
    best_score = old_score
    match_type = f"Historical - {old_type}"
    matched_name = row["old_name"]
```

We compare the search query against both the current and previous company names, then select whichever produces the higher score.

For example, using the historical name relationship identified in Step 1\:

User searches for

**Everline Foods Pvt Ltd**

Current name

**Quillon Agro India Private Limited**

Lower similarity

Previous name

**Everline Foods Pvt Ltd**

# 100%

---

Returned company

**Quillon Agro India Private Limited**

Historical - Exact Match

The user can discover a company even if they only know its previous name.

## 3.6 Understanding the ranking system

Our search engine uses the following scoring hierarchy.

Custom ranking policy using the default minimum score of 65. Historical matches use the same scoring rules.

### What is a threshold?

```python
threshold = 65
```

A threshold is the minimum score required for a company to appear in the results.

- A low threshold returns more results but may include irrelevant companies.
- A high threshold returns fewer results but may miss heavily misspelled names.

We will start with 65 and adjust it after testing.

### Experiment with the threshold

Minimum match score

> **Slider**
>
> Current value unavailable.
>
> **Range:** 0 to 100
>
> **Step:** 1
>
> **Scale labels:** 0 - 0 · 50 - 50 · 100 - 100

Maximum results

> **Slider**
>
> Current value unavailable.
>
> **Range:** 1 to 10
>
> **Step:** 1

---

**Matching companies:**

Illustrative scores and sample candidates for demonstrating filtering and ranking, not measured CSV search results.

## 3.7 Connect the search engine to Streamlit

Now we need to connect `search_engine.py` to our dashboard.

Replace your existing `app.py` with the following complete code.

```python

import streamlit as st
from preprocessing import load_data
from search_engine import search_companies

st.set_page_config(
    page_title="Smart Company Search",
    page_icon="🔍",
    layout="wide"
)

st.title("Smart Company Search")

st.write(
    "Search companies using current names, "
    "previous names, partial names or spelling variations."
)

@st.cache_data
def get_data():
    return load_data()

df = get_data()

# Dashboard statistics
col1, col2, col3 = st.columns(3)

col1.metric("Total Companies", len(df))

col2.metric(
    "Active Companies",
    int((df["status"] == "Active").sum())
)

col3.metric(
    "Historical Names",
    int((df["old_name"] != "").sum())
)

st.divider()

# Search settings
with st.sidebar:
    st.header("Search Settings")

    threshold = st.slider(
        "Minimum Match Score",
        min_value=0,
        max_value=100,
        value=65
    )

    limit = st.selectbox(
        "Maximum Results",
        options=[5, 10, 20, 50],
        index=1
    )

# Search input
query = st.text_input(
    "Enter Company Name",
    placeholder="Example: Chandika Textils"
)

# Columns displayed to the user
display_columns = [
    "name",
    "old_name",
    "company_number",
    "state",
    "incorporated",
    "status",
    "paid_up_capital_inr",
    "match_score",
    "match_type",
    "matched_name"
]

# Execute search
if query.strip():

    if len(query.strip()) < 2:
        st.warning("Enter at least two characters.")

    else:
        results = search_companies(
            query=query,
            df=df,
            threshold=threshold,
            limit=limit
        )

        if results.empty:
            st.warning(
                "No matching companies found. "
                "Try a different name or lower the match score."
            )

        else:
            st.success(
                f"Showing {len(results)} matching companies."
            )

            st.subheader("Best Match")

            best_match = results.iloc[0]

            st.write(f"**{best_match['name']}**")

            st.metric(
                "Match Score",
                f"{best_match['match_score']:.2f}/100"
            )

            st.write(
                f"Match Type: {best_match['match_type']}"
            )

            st.write(
                f"Matched Name: {best_match['matched_name']}"
            )

            st.divider()

            st.subheader("Search Results")

            st.dataframe(
                results[display_columns],
                use_container_width=True,
                hide_index=True
            )

else:
    st.info(
        "Enter a company name to start searching."
    )
```

## 3.8 Understand the new dashboard code

| Code | Purpose |
|--------|--------|
| `from search_engine import search_companies` | Imports our intelligent search function |
| `st.text_input()` | Creates the search bar |
| `st.sidebar` | Creates a settings panel |
| `st.slider()` | Allows users to adjust the minimum match score |
| `st.selectbox()` | Allows users to choose the maximum number of results |
| `results.empty` | Checks whether any matches were found |
| `results.iloc[0]` | Retrieves the highest-ranked company |
| `st.warning()` | Displays a warning message |
| `st.success()` | Displays successful search information |

Streamlit automatically reruns the application when users change the search input or settings. We do not need JavaScript or a separate backend API.

## 3.9 Run the application

Make sure you save all three Python files.

Run this command in the terminal\:

```bash
python -m streamlit run app.py
```

If you encounter `ModuleNotFoundError: No module named 'rapidfuzz'`, run\:

```bash
python -m pip install rapidfuzz
```

Then restart the application.

## 3.10 Test the intelligent search

Use the following test cases to check your search functionality.

**Search testing checklist**

/10 passed

These are expected outcomes, not confirmed test results. Check whether the expected company appears at or near the top of the results.

## 3.11 Current limitations

Our search engine is functional in design, but there are still improvements to make.

| Limitation | Planned improvement |
|--------|--------|
| Common words such as India and Limited can inflate similarity | Improve company-specific ranking |
| Short queries may return irrelevant companies | Introduce query-length-based rules |
| Fixed minimum score of 65 | Tune using real test cases |
| Acronyms may not match full company names | Implement acronym matching |
| Similar names may receive identical scores | Improve tie-breaking |
| Basic dashboard appearance | Add professional UI and filters |

We do not need embeddings, vector databases or an LLM at this stage. Searching approximately 600 company records using RapidFuzz is a reasonable starting approach.

## Project progress

**Development roadmap**

Step 3 of 8

The initial threshold, scoring ranges and ranking priorities are design decisions I have made for this version. They are not yet validated against the full dataset, and I have not executed this implementation in your local environment.

Complete the test cases and reply **"Done"**\.

In **Step 4: Advanced Ranking and Search Accuracy**, we will improve acronym matching, reduce false positives, handle company suffixes intelligently, improve tie-breaking and make the search results more reliable.

## Prompt:
30/12/2026, 19:23:49

The intelligent search functionality is implemented. Let's move to the testing part. Can you help me test different search cases and check whether the results are accurate? Also, help me identify and fix any issues before moving to the next step.

## Response:
30/12/2026, 19:23:51 · gpt-6-2

> **Inspecting Companies CSV Data**
>
> 
>
> **Inspecting Companies CSV Data**
>
>
> **Comparing Fuzzy Company Search Strategies**
>
> 
>
> **Comparing Fuzzy Company Search Strategies**
>
>
> **Worked**
>
> 
>
> **Inspected company CSV data and checked duplicate records**
>
> 
>
> **Checking Duplicate Company Records**
>
>
> **Worked**
>
> 
>
> Worked for 44s

# Step 4: Search Testing, Accuracy and Bug Fixing

Before improving the dashboard, we need to verify that the search engine actually returns the correct companies.

A search engine that returns ten results is not necessarily accurate. The correct company should appear near the top, and unrelated companies should be excluded as much as possible.

I have reopened your original CSV file and confirmed that it contains 600 records and seven columns. RapidFuzz is also available in my testing environment, so I can test the matching logic from our previous step against your actual dataset.

We will focus on three areas\:

- **Functional testing\:** Does each search feature work correctly?
- **Accuracy testing\:** Does the intended company appear at the top?
- **Edge-case testing\:** How does the application handle invalid, short or unrelated queries?

## 4.1 Actual test results from your dataset

I reconstructed the search algorithm we wrote in Step 3 and executed it against all 600 company records.

| Search input | Observed result | Assessment |
|--------|--------|--------|
| Chandika Textiles Private Limited | Correct name ranked first | Pass |
| Chandika Textils | India Private Limited variant ranked first | Needs improvement |
| Bluepeak Infra | Bluepeak Infra India Limited | Pass |
| Everline Foods Pvt Ltd | Quillon Agro India Private Limited | Pass |
| PARVATIYA TRADING | Parvatiya Trading Private Limited | Pass |
| Chandika Textiles Pvt Ltd | Correct name ranked first | Pass |
| Infra Bluepeak | Aarohan Infra (India) Private Limited | Fail |
| Bluepek Infra | Aarohan Infra (India) Private Limited | Fail |
| zzzzzzzzzz | No results | Pass |
| a | No results | Pass |
| Empty input | No results | Pass |
| Limited | All 600 companies qualify | Fail |
| Private Limited | 594 companies qualify | Fail |
| \!\!\! | No results | Pass |

Passed

# 9

Needs improvement

# 1

Failed

# 4

14 selected test cases. This is a functional test summary, not an overall accuracy measurement for the entire search engine.

The biggest issue is that common words such as `Infra`, `Private` and `Limited` are influencing the similarity scores too heavily.

## 4.2 Problems identified

### Problem 1: Too many irrelevant matches

Even when the user enters an exact company name, hundreds of records can qualify under our existing threshold of 65.

Number of qualifying records before the top-10 limit

The top-10 limit hides many of these weak matches, but it does not solve the underlying ranking problem.

### Problem 2: Spelling mistakes can return the wrong company

Searching for `Bluepek Infra` returned `Aarohan Infra (India) Private Limited` first.

RapidFuzz found similarity in the word `Infra`, but our scoring algorithm did not sufficiently prioritize the distinctive word `Bluepeak`\.

### Problem 3: Reordered words produce inaccurate rankings

Searching for `Infra Bluepeak` also returned an Aarohan company first.

The previous algorithm uses `WRatio()`, but that alone is not sufficient to guarantee reliable ranking for this dataset.

### Problem 4: Identical company names

The dataset contains multiple records with identical company names. For example, more than one record has the name `Chandika Textiles Private Limited`\.

We must distinguish between duplicate rows and duplicate company names. They are not the same thing.

We should preserve distinct company records and use their company identification numbers to distinguish them. A name search alone cannot always determine which registered company the user intended.

## 4.3 Fix the search engine

We will improve the existing search engine rather than rebuild the entire project.

The changes are\:

- Remove common legal suffixes when calculating fuzzy similarity.
- Preserve full-name exact matching.
- Reject searches containing only generic legal suffixes.
- Improve matching when words are entered in a different order.
- Preserve distinct company records even if their names are identical.

### Replace `search_engine.py`

You do not need to change `preprocessing.py`\.

Replace the existing code in `search_engine.py` with this improved version.

```python

import pandas as pd
from rapidfuzz import fuzz
from preprocessing import normalize_name

# Common legal words that can affect search accuracy
LEGAL_WORDS = {
    "private",
    "limited",
    "llp",
    "company",
    "corporation"
}

def get_core_name(name):
    """
    Remove common legal words from a normalized name.
    """

    words = name.split()

    filtered_words = [
        word for word in words
        if word not in LEGAL_WORDS
    ]

    return " ".join(filtered_words)

def calculate_score(query, company_name):

    # Ignore empty values
    if not query or not company_name:
        return 0.0, "No Match"

    # Extract meaningful company names
    query_core = get_core_name(query)
    company_core = get_core_name(company_name)

    # Reject generic or very short searches
    if len(query_core) < 3 or not company_core:
        return 0.0, "No Match"

    # 1. Full exact match
    if query == company_name:
        return 100.0, "Exact Match"

    # 2. Exact match without legal words
    if query_core == company_core:
        return 98.0, "Core Name Match"

    # 3. Reordered words
    if sorted(query_core.split()) == sorted(
        company_core.split()
    ):
        return 97.0, "Reordered Match"

    # 4. Partial matching
    if query_core in company_core:
        coverage = len(query_core) / len(company_core)

        score = 90 + (8 * coverage)

        return score, "Partial Match"

    # Avoid fuzzy matching very short queries
    if len(query_core) < 4:
        return 0.0, "No Match"

    # 5. Fuzzy matching
    score = fuzz.WRatio(
        query_core,
        company_core
    )

    return min(score, 89.0), "Fuzzy Match"

def search_companies(query, df, threshold=65, limit=10):

    query = normalize_name(query)

    result_columns = list(df.columns) + [
        "match_score",
        "match_type",
        "matched_name"
    ]

    query_core = get_core_name(query)

    if len(query_core) < 3:
        return pd.DataFrame(columns=result_columns)

    results = []

    for _, row in df.iterrows():

        current_score, current_type = calculate_score(
            query,
            row["normalized_name"]
        )

        old_score, old_type = calculate_score(
            query,
            row["normalized_old_name"]
        )

        # Choose the stronger match
        if old_score > current_score:
            best_score = old_score
            match_type = f"Historical - {old_type}"
            matched_name = row["old_name"]

        else:
            best_score = current_score
            match_type = current_type
            matched_name = row["name"]

        # Exclude zero scores and weak matches
        if best_score > 0 and best_score >= threshold:

            result = row.to_dict()

            result["match_score"] = round(best_score, 2)
            result["match_type"] = match_type
            result["matched_name"] = matched_name

            results.append(result)

    if not results:
        return pd.DataFrame(columns=result_columns)

    result_df = pd.DataFrame(results)

    # Sort by score, name and company identification number
    result_df = result_df.sort_values(
        by=["match_score", "name", "company_number"],
        ascending=[False, True, True]
    )

    return result_df.head(limit).reset_index(drop=True)
```

## 4.4 Understanding the improvements

### A. Core name extraction

Instead of comparing the complete company name during fuzzy matching, we remove common legal words.

| Normalized company name | Core name |
|--------|--------|
| chandika textiles private limited | chandika textiles |
| bluepeak infra india limited | bluepeak infra india |

Now the similarity calculation focuses more on the meaningful parts of the company name.

We are not deleting these words from the original dataset. We are only excluding them from certain search comparisons.

### B. Improved ranking priorities

These are custom relevance scores, not statistical confidence percentages. Partial and reordered scores can overlap under this scoring policy.

### C. Deterministic tie-breaking

```python
by=["match_score", "name", "company_number"]
```

If two companies receive the same score, we sort them alphabetically and then by their company identification number.

This ensures consistent results each time the same search is performed. It does not imply that one identical-name company is more relevant than another.

## 4.5 Before and after comparison

I tested the core-name filtering improvement separately against your actual CSV.

Original

Improved

Qualifying records before the result limit, using a threshold of 65. Fewer candidates do not automatically mean higher accuracy, so we also need to verify the top-ranked results.

| Query | Original top result | Improved top result |
|--------|--------|--------|
| Bluepek Infra | Aarohan Infra (India) Private Limited | Bluepeak Infra Private Limited |
| Infra Bluepeak | Aarohan Infra (India) Private Limited | Bluepeak Infra India Limited |
| Chandika Textils | Chandika Textiles India Private Limited | Chandika Textiles Private Limited |

The core-name improvement produces more relevant results in these cases. The additional reordered-word rule in the replacement code may further change the ranking.

---

# 4.6 Automated testing using Pytest

Manually testing the search bar every time we modify the code is inefficient. We should create automated tests that verify whether the application continues working after future changes.

### Create a `tests` folder

Inside that folder, create a file named `test_search.py`\.

**smart-company-search/**

data/

companies.csv

tests/

**test\_search.py**   
New file

Paste this code into `tests/test_search.py`\.

```python

import pytest

from preprocessing import load_data
from search_engine import search_companies

@pytest.fixture(scope="module")
def dataset():
    return load_data()

# Test 1: Dataset loading
def test_dataset_loading(dataset):
    assert len(dataset) == 600

# Test 2: Exact matching
def test_exact_match(dataset):

    results = search_companies(
        "Chandika Textiles Private Limited",
        dataset
    )

    assert not results.empty

    assert results.iloc[0]["name"] == (
        "Chandika Textiles Private Limited"
    )

    assert results.iloc[0]["match_score"] == 100

# Test 3: Spelling mistake
def test_spelling_mistake(dataset):

    results = search_companies(
        "Chandika Textils",
        dataset
    )

    assert not results.empty

    assert results.iloc[0]["name"] == (
        "Chandika Textiles Private Limited"
    )

# Test 4: Partial matching
def test_partial_match(dataset):

    results = search_companies(
        "Bluepeak Infra",
        dataset
    )

    assert not results.empty

    assert "bluepeak infra" in (
        results.iloc[0]["name"].lower()
    )

# Test 5: Historical name
def test_historical_name(dataset):

    results = search_companies(
        "Everline Foods Pvt Ltd",
        dataset
    )

    assert not results.empty

    assert results.iloc[0]["name"] == (
        "Quillon Agro India Private Limited"
    )

    assert "Historical" in (
        results.iloc[0]["match_type"]
    )

# Test 6: Case insensitive search
def test_case_insensitive(dataset):

    result1 = search_companies(
        "PARVATIYA TRADING",
        dataset
    )

    result2 = search_companies(
        "parvatiya trading",
        dataset
    )

    assert not result1.empty
    assert result1.equals(result2)

# Test 7: Abbreviation matching
def test_abbreviation(dataset):

    results = search_companies(
        "Chandika Textiles Pvt Ltd",
        dataset
    )

    assert not results.empty

    assert results.iloc[0]["match_score"] == 100

# Test 8: Reordered words
def test_reordered_words(dataset):

    results = search_companies(
        "Infra Bluepeak",
        dataset
    )

    assert not results.empty

    assert "bluepeak infra" in (
        results.iloc[0]["name"].lower()
    )

# Test 9: Another spelling mistake
def test_bluepeak_typo(dataset):

    results = search_companies(
        "Bluepek Infra",
        dataset
    )

    assert not results.empty

    assert "bluepeak infra" in (
        results.iloc[0]["name"].lower()
    )

# Tests 10-15: Invalid or unrelated inputs
@pytest.mark.parametrize(
    "query",
    [
        "",
        "a",
        "!!!",
        "limited",
        "private limited",
        "zzzzzzzzzz"
    ]
)
def test_invalid_queries(dataset, query):

    results = search_companies(query, dataset)

    assert results.empty

# Test 16: Result limit
def test_result_limit(dataset):

    results = search_companies(
        "Chandika",
        dataset,
        limit=5
    )

    assert 0 < len(results) <= 5

# Test 17: Ranking order
def test_ranking_order(dataset):

    results = search_companies(
        "Bluepeak",
        dataset
    )

    assert not results.empty

    assert results["match_score"].is_monotonic_decreasing

# Test 18: Minimum threshold
def test_threshold(dataset):

    results = search_companies(
        "Chandika Textiles Private Limited",
        dataset,
        threshold=95
    )

    assert not results.empty

    assert (results["match_score"] >= 95).all()

# Test 19: Preserve distinct company records
def test_same_name_companies(dataset):

    results = search_companies(
        "Chandika Textiles Private Limited",
        dataset,
        threshold=100,
        limit=600
    )

    exact_current_names = results[
        results["name"] ==
        "Chandika Textiles Private Limited"
    ]

    assert len(exact_current_names) == 3

    assert exact_current_names[
        "company_number"
    ].nunique() == 3
```

## 4.7 Understanding Pytest

| Concept | Explanation |
|--------|--------|
| `assert` | Checks whether a condition is true |
| `test_` | Naming convention Pytest uses to discover tests |
| `@pytest.fixture` | Provides reusable data to test functions |
| `scope="module"` | Loads the dataset once for this test file |
| `@pytest.mark.parametrize` | Runs the same test with multiple inputs |
| `results.iloc[0]` | Retrieves the highest-ranked result |
| `results.empty` | Checks whether no companies were returned |

For example\:

```python
assert 10 > 5
```

This test passes because the condition is true.

```python
assert 10 == 5
```

This test fails because the condition is false.

We use the same principle to verify search results automatically.

## 4.8 Run the automated tests

Open the VS Code terminal from your main project folder.

Install Pytest if necessary\:

```bash
python -m pip install pytest
```

Run all tests\:

```bash
python -m pytest -v
```

The `-v` option stands for verbose mode. It displays the individual test names and results.

### Expected terminal output

TERMINAL - Expected output

---

PS smart-company-search> python -m pytest -v

collected 19 items

---

19 passed

This is the expected output, not an actual execution of the complete replacement test suite.

If any test fails, Pytest will show which condition failed and help us identify the problem.

## 4.9 Manual dashboard testing

Automated tests verify the Python search engine, but we also need to check the user interface.

Restart Streamlit\:

```bash
python -m streamlit run app.py
```

**Manual testing checklist**

/

## 4.10 Remaining limitations

There are still some issues that we should address before considering the application production-ready.

| Issue | Status |
|--------|--------|
| Common legal words affecting fuzzy scores | Improved |
| Incorrect reordered-name results | Improved |
| Generic suffix-only searches | Fixed in revised logic |
| Historical name matching | Supported |
| Duplicate company names | Preserved |
| Acronym matching | Not implemented |
| Company number search | Not implemented |
| State and status filtering | Pending |
| Full dataset accuracy benchmark | Pending |
| Professional dashboard design | Pending |

I also identified **176 repeated company-name occurrences beyond the first occurrence of each name**, while all 600 company identification numbers are unique.

For example\:

| Company name | State | Company number |
|--------|--------|--------|
| Chandika Textiles Private Limited | Uttar Pradesh | U63241UP2023PTC100000 |
| Chandika Textiles Private Limited | West Bengal | U64234WB1998PTC181515 |
| Chandika Textiles Private Limited | Karnataka | U48131KA2018PTC181652 |

This makes state filtering and company number search particularly useful for your project.

## Project progress

**Your next action\:** Replace `search_engine.py`, create `tests/test_search.py`, and run `python -m pytest -v`\.

Share your terminal output with me, including any failed tests. I have verified the original algorithm and the core-name filtering improvement against your CSV, but I cannot yet confirm that all 19 tests pass with the complete replacement code on your computer.

Once the tests pass, we can move to **Step 5: Professional Dashboard Development**, including state filters, company status filters, result cards, company identification number search and a cleaner user interface.

## Prompt:
30/12/2026, 19:26:43

Let's move to Step 5 and start building the professional dashboard. I want a clean and user-friendly design with search filters, company details, and properly displayed results. Please guide me through the implementation step by step.

## Response:
30/12/2026, 19:26:45 · gpt-6-2

# Step 5: Professional Dashboard Development

Now we will transform our basic Streamlit application into a clean, professional company search dashboard.

We will continue using Python and Streamlit. There is no need to introduce React or another frontend framework for this project.

One important point: you haven't shared the automated test results from Step 4 yet. We can proceed with the dashboard, but we should verify those tests before final deployment.

## 5.1 Dashboard requirements

| Feature | Purpose |
|--------|--------|
| Professional header | Clear application identity |
| Dashboard statistics | Dataset overview |
| Intelligent search bar | Find companies quickly |
| State filter | Filter by registered location |
| Status filter | Filter by company status |
| Match score filter | Control search relevance |
| Company number search | Identify specific registered companies |
| Company result cards | Display readable search results |
| Expandable company details | Display complete information |
| Table view | Compare multiple companies |
| CSV download | Export search results |
| Empty-state messages | Guide users when no results exist |

## 5.2 Dashboard design preview

This is the visual layout we are aiming to achieve.

# Company Search

INTELLIGENT COMPANY DIRECTORY

## Find a company

Search by current name, previous name or company number.

Chandika Textils

Registered state

All states

Company status

All statuses

---

**Search results**

Smart Company Search · Python &amp; RapidFuzz

Proposed dashboard mockup. The displayed match scores are illustrative, not newly measured search results.

## 5.3 Choose the design system

We will use a consistent set of colors throughout the application.

The design will use readable typography, consistent spacing, subtle borders and minimal decoration. We will avoid excessive animations because they do not improve the search experience.

## 5.4 Update the project structure

We will introduce two new files for styling and theme configuration.

**smart-company-search/**

.streamlit/

config.toml   
New

assets/

style.css   
New

data/

companies.csv

tests/

test\_search.py

Your existing preprocessing and intelligent search functions will remain unchanged.

---

## 5.5 Configure the Streamlit theme

Create a folder named `.streamlit` in your main project directory.

Inside it, create a file named `config.toml`\.

```toml

[theme]
primaryColor = "#2563EB"
backgroundColor = "#F8FAFC"
secondaryBackgroundColor = "#FFFFFF"
textColor = "#0F172A"
font = "sans serif"

[server]
headless = true
```

### Understanding the configuration

| Property | Purpose |
|--------|--------|
| `primaryColor` | Buttons and interactive controls |
| `backgroundColor` | Main application background |
| `secondaryBackgroundColor` | Secondary interface elements |
| `textColor` | Default text color |
| `font` | Application typography |
| `headless` | Runs the server without automatically opening a browser |

Streamlit reads this configuration automatically when launched from your project directory.

## 5.6 Add custom CSS styling

Create a folder named `assets`\.

Inside it, create a file named `style.css`\.

```css

/* Main application layout */

.block-container {
    max-width: 1400px;
    padding-top: 2.5rem;
    padding-bottom: 2rem;
}

/* Typography */

h1, h2, h3 {
    color: #0F172A;
    letter-spacing: -0.5px;
}

/* Dashboard metric cards */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 5px rgba(15, 23, 42, 0.04);
}

[data-testid="stMetricValue"] {
    color: #2563EB;
    font-weight: 700;
}

/* Search input */

.stTextInput input {
    border-radius: 8px;
    font-size: 16px;
}

/* Buttons */

.stButton button,
.stDownloadButton button {
    border-radius: 8px;
    font-weight: 600;
}

/* Company result cards */

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px;
}

/* Sidebar */

[data-testid="stSidebar"] {
    border-right: 1px solid #E2E8F0;
}

/* Expandable details */

[data-testid="stExpander"] {
    border-radius: 8px;
}

/* Data table */

[data-testid="stDataFrame"] {
    border-radius: 10px;
}

/* Footer */

.dashboard-footer {
    text-align: center;
    color: #64748B;
    font-size: 13px;
    padding: 20px 0;
}
```

CSS stands for Cascading Style Sheets. It controls the appearance of our application.

For example, `border-radius: 12px` creates rounded corners, while `padding: 18px` adds internal spacing to a component.

Some Streamlit-specific CSS selectors may change between library versions. Our application will still function if a cosmetic selector stops working.

---

# 5.7 Build the complete professional dashboard

Replace your existing `app.py` with the following code.

This version includes the search interface, filters, company number matching, result cards, table view and CSV export.

```python

from pathlib import Path

import pandas as pd
import streamlit as st

from preprocessing import load_data
from search_engine import search_companies

# -------------------------------------
# 1. PAGE CONFIGURATION
# -------------------------------------

st.set_page_config(
    page_title="Smart Company Search",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------
# 2. LOAD CUSTOM CSS
# -------------------------------------

def load_css():

    css_path = (
        Path(__file__).parent / "assets" / "style.css"
    )

    if css_path.exists():

        css = css_path.read_text(encoding="utf-8")

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )

load_css()

# -------------------------------------
# 3. LOAD COMPANY DATA
# -------------------------------------

@st.cache_data
def get_data():
    return load_data()

df = get_data()

# -------------------------------------
# 4. HELPER FUNCTIONS
# -------------------------------------

def format_currency(value):

    if pd.isna(value):
        return "Not available"

    try:
        return f"₹{float(value):,.0f}"

    except (ValueError, TypeError):
        return "Not available"

def format_date(value):

    if pd.isna(value):
        return "Not available"

    return str(value)

def display_company_card(company):

    with st.container(border=True):

        left, right = st.columns([4, 1])

        with left:

            st.subheader(company["name"])

            st.caption(
                f"Company Number: "
                f"{company['company_number']}"
            )

        with right:

            st.metric(
                "Match Score",
                f"{company['match_score']:.1f}/100"
            )

        score = float(company["match_score"])

        st.progress(
            max(0.0, min(score / 100, 1.0))
        )

        st.caption(
            f"Match Type: {company['match_type']}"
        )

        col1, col2, col3 = st.columns(3)

        col1.markdown("**Registered State**")
        col1.write(company["state"])

        col2.markdown("**Company Status**")
        col2.write(company["status"])

        col3.markdown("**Paid-up Capital**")
        col3.write(
            format_currency(
                company["paid_up_capital_inr"]
            )
        )

        with st.expander("View Company Details"):

            detail1, detail2 = st.columns(2)

            with detail1:

                st.markdown("**Current Company Name**")
                st.write(company["name"])

                st.markdown("**Previous Company Name**")
                st.write(
                    company["old_name"]
                    or "Not available"
                )

                st.markdown("**Company Number**")
                st.code(
                    str(company["company_number"]),
                    language=None
                )

            with detail2:

                st.markdown("**Incorporation Date**")
                st.write(
                    format_date(
                        company["incorporated"]
                    )
                )

                st.markdown("**Matched Name**")
                st.write(company["matched_name"])

                st.markdown("**Match Type**")
                st.write(company["match_type"])

# -------------------------------------
# 5. SIDEBAR FILTERS
# -------------------------------------

with st.sidebar:

    st.title("Search Filters")

    st.caption(
        "Refine your company search results."
    )

    search_type = st.radio(
        "Search By",
        options=[
            "Company Name",
            "Company Number"
        ]
    )

    st.divider()

    states = sorted(
        df["state"].dropna().unique().tolist()
    )

    selected_states = st.multiselect(
        "Registered State",
        options=states,
        placeholder="All states"
    )

    statuses = sorted(
        df["status"].dropna().unique().tolist()
    )

    selected_statuses = st.multiselect(
        "Company Status",
        options=statuses,
        placeholder="All statuses"
    )

    threshold = st.slider(
        "Minimum Match Score",
        min_value=50,
        max_value=100,
        value=65,
        step=5,
        disabled=(
            search_type == "Company Number"
        )
    )

    limit = st.selectbox(
        "Maximum Results",
        options=[5, 10, 20, 50],
        index=1
    )

    st.divider()

    st.caption(
        "Search powered by RapidFuzz"
    )

# -------------------------------------
# 6. APPLICATION HEADER
# -------------------------------------

st.title("Smart Company Search")

st.markdown(
    "Discover companies using intelligent "
    "name matching and historical records."
)

# -------------------------------------
# 7. DASHBOARD STATISTICS
# -------------------------------------

total_companies = len(df)

active_companies = int(
    (
        df["status"].astype(str)
        .str.strip()
        .str.lower() == "active"
    ).sum()
)

historical_names = int(
    (df["old_name"] != "").sum()
)

total_states = df["state"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Companies",
    total_companies
)

col2.metric(
    "Active Companies",
    active_companies
)

col3.metric(
    "Historical Names",
    historical_names
)

col4.metric(
    "Registered States",
    total_states
)

st.divider()

# -------------------------------------
# 8. APPLY FILTERS BEFORE SEARCHING
# -------------------------------------

filtered_df = df.copy()

if selected_states:

    filtered_df = filtered_df[
        filtered_df["state"].isin(
            selected_states
        )
    ]

if selected_statuses:

    filtered_df = filtered_df[
        filtered_df["status"].isin(
            selected_statuses
        )
    ]

# -------------------------------------
# 9. SEARCH INPUT
# -------------------------------------

st.subheader("Find a Company")

if search_type == "Company Name":

    placeholder = (
        "Example: Chandika Textils"
    )

else:

    placeholder = (
        "Enter a company identification number"
    )

query = st.text_input(
    "Search",
    placeholder=placeholder,
    label_visibility="collapsed"
)

query = query.strip()

st.caption(
    f"{len(filtered_df)} companies available "
    f"within the selected filters."
)

# -------------------------------------
# 10. EXECUTE SEARCH
# -------------------------------------

if not query:

    st.info(
        "Enter a company name or identification "
        "number to begin searching."
    )

    st.markdown("#### Search Examples")

    st.write("Current name: Chandika Textiles")
    st.write("Spelling variation: Bluepek Infra")
    st.write("Previous name: Everline Foods Pvt Ltd")

    st.stop()

if len(query) < 3:

    st.warning(
        "Please enter at least three characters."
    )

    st.stop()

if filtered_df.empty:

    st.warning(
        "No companies match the selected filters."
    )

    st.stop()

if search_type == "Company Name":

    results = search_companies(
        query=query,
        df=filtered_df,
        threshold=threshold,
        limit=limit
    )

else:

    # Company numbers require exact matching
    normalized_query = query.upper()

    results = filtered_df[
        filtered_df["company_number"]
        .astype(str)
        .str.strip()
        .str.upper() == normalized_query
    ].copy()

    results["match_score"] = 100.0

    results["match_type"] = (
        "Exact Company Number"
    )

    results["matched_name"] = results["name"]

    results = results.head(limit)

# -------------------------------------
# 11. HANDLE NO RESULTS
# -------------------------------------

if results.empty:

    st.warning("No matching companies found.")

    st.write(
        "Try another company name, check the "
        "identification number, or adjust your filters."
    )

    st.stop()

# -------------------------------------
# 12. RESULTS HEADER
# -------------------------------------

st.divider()

header_col, view_col = st.columns([3, 1])

with header_col:

    st.subheader("Search Results")

    st.caption(
        f"Showing {len(results)} matching companies."
    )

with view_col:

    view_type = st.radio(
        "Display Mode",
        ["Cards", "Table"],
        horizontal=True
    )

# -------------------------------------
# 13. DISPLAY SEARCH RESULTS
# -------------------------------------

display_columns = [
    "name",
    "company_number",
    "old_name",
    "state",
    "incorporated",
    "status",
    "paid_up_capital_inr",
    "match_score",
    "match_type",
    "matched_name"
]

if view_type == "Cards":

    for _, company in results.iterrows():

        display_company_card(company)

else:

    st.dataframe(
        results[display_columns],
        hide_index=True,
        use_container_width=True,

        column_config={

            "name": "Company Name",

            "company_number": "Company Number",

            "old_name": "Previous Name",

            "state": "Registered State",

            "incorporated": "Incorporation Date",

            "status": "Company Status",

            "paid_up_capital_inr":
                st.column_config.NumberColumn(
                    "Paid-up Capital (INR)",
                    format="₹%.0f"
                ),

            "match_score":
                st.column_config.ProgressColumn(
                    "Match Score",
                    min_value=0,
                    max_value=100,
                    format="%.1f"
                ),

            "match_type": "Match Type",

            "matched_name": "Matched Name"
        }
    )

# -------------------------------------
# 14. DOWNLOAD SEARCH RESULTS
# -------------------------------------

st.divider()

csv_data = results[
    display_columns
].to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="Download Search Results (CSV)",
    data=csv_data,
    file_name="company_search_results.csv",
    mime="text/csv"
)

# -------------------------------------
# 15. FOOTER
# -------------------------------------

st.markdown(
    """
    <div class="dashboard-footer">
        Smart Company Search |
        Powered by Python, Streamlit and RapidFuzz
    </div>
    """,
    unsafe_allow_html=True
)
```

---

## 5.8 Understanding the important new concepts

### A. State and status filtering

```python
filtered_df = filtered_df[
    filtered_df["state"].isin(selected_states)
]
```

The `isin()` function checks whether each company's state belongs to the selected list of states.

For example\:

| Selected filters | Companies searched |
|--------|--------|
| Karnataka | Only Karnataka companies |
| Karnataka + West Bengal | Companies registered in either state |
| Karnataka + Active status | Only active companies registered in Karnataka |
| No filters | All companies |

### Why filter before searching?

Incorrect approach

Relevant companies outside the initial top 10 may be missed.

Correct approach

Ranks companies within the user's selected filters.

Our implementation uses the second approach.

### B. Company number search

Company numbers are unique identifiers, unlike company names.

For example, these two records can have the same company name but different company numbers\:

| Company name | Company number |
|--------|--------|
| Chandika Textiles Private Limited | U63241UP2023PTC100000 |
| Chandika Textiles Private Limited | U64234WB1998PTC181515 |

We use exact matching for company numbers instead of fuzzy matching.

A single incorrect character in an identification number could refer to a different company. Automatically treating similar identification numbers as correct would be unreliable.

### C. Company result cards

```python
def display_company_card(company):
```

This function creates a reusable company card.

Instead of writing separate UI code for every company, we call the same function repeatedly.

```python
for _, company in results.iterrows():
    display_company_card(company)
```

If the search returns five companies, this function generates five cards. If it returns ten, it generates ten cards.

### D. Match score progress bar

```python
st.progress(score / 100)
```

Streamlit progress bars accept values between 0 and 1.

| Match score | Progress value |
|--------|--------|
| 100 | 1.00 |
| 89 | 0.89 |
| 65 | 0.65 |

The progress bar makes it easier for users to compare relevance scores visually.

### E. CSV export

```python
csv_data = results[display_columns].to_csv(
    index=False
).encode("utf-8-sig")
```

This converts the search results into a downloadable CSV file.

The `utf-8-sig` encoding helps spreadsheet applications such as Excel display special characters correctly.

Only the displayed search results are exported, not the entire original dataset.

## 5.9 Card view vs table view

The application supports two display modes because different users may prefer different ways of reviewing results.

**Company results**

- Cards
- Table
Current selection unavailable.

Interactive display-mode preview using sample identical-name company records.

Card view is better for examining individual company details. Table view is better for comparing multiple records quickly.

---

## 5.10 Run the updated application

Save the following files\:

`app.py`, `assets/style.css` and `.streamlit/config.toml`\.

Stop your existing Streamlit server by pressing `Ctrl + C` in the terminal.

Restart it\:

```bash
python -m streamlit run app.py
```

Open\:

[localhost](http://localhost:8501/?utm_source=chatgpt.com)

If the new theme does not appear, restart the server and refresh the browser.

## 5.11 Test the dashboard

After launching the application, verify each feature.

**Dashboard testing checklist**

/

# %

[Copy test report]

## 5.12 Common errors and solutions

| Error | Solution |
|--------|--------|
| CSS styling not applied | Check `assets/style.css` location |
| Theme not changing | Restart the Streamlit server |
| `ModuleNotFoundError` | Activate the virtual environment and install the missing package |
| `KeyError: match_score` | Verify that the latest search engine code is saved |
| No results after filtering | Clear or adjust the selected filters |
| `FileNotFoundError` | Check the CSV filename and folder structure |
| Old dataset appearing | Restart Streamlit or clear its data cache |

## 5.13 Current project status

**Development progress**

Step 5 of 8

### Implementation decisions and limitations

I have chosen a light blue professional theme, exact company number matching, multiselect filters, card and table display modes, and a default search threshold of 65. These are adjustable design decisions, not mandatory project requirements.

The complete dashboard code has not been executed or visually verified in your local environment. The mockups show the intended appearance, and the actual Streamlit layout may differ slightly.

Once you have implemented the dashboard, reply **"Done"**, preferably with a screenshot of your application.

In **Step 6: Final Accuracy and Performance Validation**, we will cover automated accuracy benchmarking, search response times, false-positive detection, threshold optimization, acronym matching and final bug fixes before deployment.

## Prompt:
30/12/2026, 19:29:36

The dashboard is completed. Let's do the final review of the project, including accuracy, performance, and documentation. Please check whether everything is ready for submission. Only report the final status and any remaining issues without changing anything.

## Response:
30/12/2026, 19:29:37 · gpt-6-2

# Smart Company Search — Final Project Review

Overall submission status

# Conditionally Ready

The core implementation is reported complete. However, final testing, performance measurements and submission documentation have not been independently verified.

## 1\. Functional requirements

| Requirement | Status |
|--------|--------|
| CSV data loading | Completed |
| Data preprocessing | Completed |
| Exact company name matching | Implemented |
| Spelling mistake handling | Implemented |
| Partial name matching | Implemented |
| Historical company name search | Implemented |
| Case-insensitive search | Implemented |
| Abbreviation normalization | Implemented |
| Reordered word matching | Implemented |
| Similarity scoring and ranking | Implemented |
| Company number search | Implemented |
| State and status filters | Implemented |
| Company details | Implemented |
| Professional dashboard | Reported complete |
| Card and table views | Implemented |
| CSV export | Implemented |
| Invalid input handling | Implemented |

## 2\. Search accuracy review

| Evaluation | Status |
|--------|--------|
| Exact matching | Supported |
| Fuzzy matching | Supported |
| Historical name matching | Supported |
| Legal suffix interference | Reduced |
| Identical company names | Handled using unique identifiers |
| False-positive detection | Partially addressed |
| Acronym matching | Not implemented |
| Automated test suite | 19 test cases prepared |
| Final automated test results | Not verified |
| Overall search accuracy | Not measured |

**Remaining issue\:** The search engine may still return irrelevant matches for short queries or companies with similar names. The default threshold of 65 has not been optimized through a comprehensive accuracy benchmark.

## 3\. Performance review

| Parameter | Assessment |
|--------|--------|
| Dataset size | Approximately 600 records |
| Search algorithm | RapidFuzz |
| Data caching | Implemented |
| Filter execution | Before search and ranking |
| Computational complexity | Approximately linear in company count for fixed-length names |
| External API dependency | None required for search |
| Machine learning dependency | None |
| Search response time | Not measured |
| Memory consumption | Not measured |
| Concurrent user testing | Not performed |

The selected architecture is appropriate for a dataset of this size. There is no obvious architectural performance bottleneck, but actual execution speed cannot be certified without measurements.

## 4\. Documentation and submission review

| Deliverable | Status |
|--------|--------|
| `app.py` | Implementation provided |
| `preprocessing.py` | Implementation provided |
| `search_engine.py` | Implementation provided |
| `data/companies.csv` | Available |
| `tests/test_search.py` | Test code provided |
| `assets/style.css` | Implementation provided |
| `.streamlit/config.toml` | Configuration provided |
| `requirements.txt` | Not verified |
| `README.md` | Not verified |
| `.gitignore` | Not verified |
| GitHub repository | Not verified |
| Live deployment | Not verified |

## 5\. Remaining issues

| Issue | Priority |
|--------|--------|
| Confirm all 19 automated tests pass | High |
| Verify final dashboard functionality | High |
| Complete and verify README documentation | High |
| Verify dependency installation using `requirements.txt` | High |
| Measure search accuracy and response time | Medium |
| Validate installation in a fresh environment | Medium |
| Verify GitHub repository and deployment, if required | High |
| Improve acronym matching | Optional |
| Further optimize fuzzy matching threshold | Optional |

## 6\. Final submission checklist

**Submission verification**

/ confirmed

## 7\. Final verdict

| Category | Final assessment |
|--------|--------|
| Project architecture | Appropriate |
| Technology selection | Appropriate |
| Core functionality | Implemented |
| User interface | Reported complete |
| Code organization | Well structured in the proposed implementation |
| Search accuracy | Requires final verification |
| Performance | Requires measurement |
| Documentation | Unverified |
| Submission readiness | Conditionally ready |

**Conclusion\:** The project design satisfies the core functional requirements of a Smart Company Search application. However, I cannot certify it as fully submission-ready until the final test results, documentation and actual project files are verified.

**Review limitation\:** This assessment is based on our development conversation, the supplied dataset information and your reported implementation progress. I have not inspected your final local source code, executed your completed application or verified your repository during this review.

**No code, files, configurations or project settings have been changed.**

## Prompt:
30/12/2026, 19:30:40

The final review is complete. Now I want to deploy the project and push the complete code to my GitHub repository. Can you guide me through the deployment process step by step and help me make sure all the required files are included?

## Response:
30/12/2026, 19:30:42 · gpt-6-2

# Step 7 &amp; 8: GitHub Submission and Deployment

We will deploy your Smart Company Search application using **GitHub and Streamlit Community Cloud**\.

The deployment workflow is straightforward: prepare the required files, test the project locally, push the code to GitHub, deploy the application and verify the public URL.

## 1\. Final project folder structure

Make sure your project contains the following files.

**smart-company-search/**

| File | Purpose |
|--------|--------|
| `app.py` | Main Streamlit application |
| `preprocessing.py` | Data cleaning and normalization |
| `search_engine.py` | Intelligent search and ranking |
| `companies.csv` | Company dataset |
| `test_search.py` | Automated tests |
| `style.css` | Dashboard styling |
| `config.toml` | Streamlit theme configuration |
| `requirements.txt` | Python dependencies |
| `README.md` | Project documentation |
| `.gitignore` | Excludes unnecessary or sensitive files |

## 2\. Create `requirements.txt`

Create this file in the main project directory.

```text

streamlit
pandas
rapidfuzz
pytest
```

This tells Streamlit Cloud which Python packages to install.

For better reproducibility, check the versions currently installed in your working environment\:

```bash
python -m pip show streamlit pandas rapidfuzz pytest
```

You can then pin the actual tested versions in `requirements.txt` using the `package==version` format.

Avoid blindly exporting every installed package using `pip freeze` if your environment contains unrelated libraries.

## 3\. Create `.gitignore`

This file prevents unnecessary files from being uploaded to GitHub.

```text

# Virtual environments
venv/
.venv/
env/

# Python cache
__pycache__/
*.pyc
*.pyo

# Testing cache
.pytest_cache/
.coverage
htmlcov/

# Environment variables and secrets
.env
.env.*
.streamlit/secrets.toml

# IDE settings
.vscode/
.idea/

# Operating system files
.DS_Store
Thumbs.db

# Log files
*.log
```

**Important\:** Do not exclude the entire `.streamlit` folder because your application requires `config.toml` for its theme.

## 4\. Create `README.md`

Your README should explain what the project does, how it works and how another developer can run it.

Create `README.md` and paste the following content.

```markdown

# Smart Company Search

An intelligent company search application built using
Python, Streamlit, Pandas and RapidFuzz.

## Project Overview

Smart Company Search helps users find companies even
when they enter incomplete names, spelling mistakes,
abbreviations or previous company names.

The application uses a CSV dataset containing
approximately 600 company records.

## Features

- Exact company name matching
- Fuzzy matching for spelling mistakes
- Partial company name search
- Historical company name search
- Case-insensitive matching
- Company abbreviation normalization
- Similarity-based result ranking
- Company identification number search
- State and company status filters
- Company details and match scores
- Card and table display modes
- CSV export
- Automated testing using Pytest

## Technology Stack

- Python
- Streamlit
- Pandas
- RapidFuzz
- CSS
- Pytest

## Search Methodology

1. Normalize the user's search query.
2. Apply selected state and status filters.
3. Compare current and historical company names.
4. Calculate exact, partial and fuzzy match scores.
5. Remove results below the selected threshold.
6. Rank matching companies by relevance.
7. Display the highest-ranked results.

Common legal words are excluded from selected
similarity calculations to reduce irrelevant matches.

## Installation

Clone the repository:

    git clone YOUR_GITHUB_REPOSITORY_URL

Navigate to the project folder:

    cd smart-company-search

Create a virtual environment:

    python -m venv venv

Activate the environment on Windows PowerShell:

    .\venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

## Running the Application

    python -m streamlit run app.py

Open the application in your browser:

    http://localhost:8501

## Example Searches

| Search Input | Search Type |
|---|---|
| Chandika Textiles Private Limited | Exact |
| Chandika Textils | Spelling variation |
| Bluepeak Infra | Partial |
| Everline Foods Pvt Ltd | Historical |
| Infra Bluepeak | Reordered words |
| U63241UP2023PTC100000 | Company number |

## Testing

Run automated tests:

    python -m pytest -v

Test results should be verified before submission.

## Limitations

- Similar company names may receive identical scores.
- Match scores represent relevance, not probabilities.
- Acronym matching is not currently implemented.
- Search accuracy depends on dataset quality.
- The dataset is not a live company registry.

## Deployment

The application is designed for deployment using
Streamlit Community Cloud.

Live application: ADD_DEPLOYED_APPLICATION_URL

## Author

ADD_YOUR_NAME
```

Replace the repository URL, author name and deployed application URL with your actual details.

Do not claim 100% accuracy or publish performance figures unless you have measured them.

## 5\. Perform final local verification

Before uploading the project, run these commands from your main project folder.

```bash
python -m pip install -r requirements.txt
```

Run the automated tests\:

```bash
python -m pytest -v
```

Launch the application\:

```bash
python -m streamlit run app.py
```

**Pre-deployment checklist**

/

Do not upload a confidential assignment dataset to a public repository without permission.

---

# 6\. Push the project to GitHub

## 6.1 Create a GitHub repository

Open [github.com](https://github.com/new?utm_source=chatgpt.com)\.

## Create a new repository

Repository name

smart-company-search

Description

Intelligent company search using Python, Streamlit and RapidFuzz.

---

**Public**

Anyone can view this repository.

**Private**

Only authorized users can access it.

---

Add a README file

Add .gitignore

Leave these initialization options unchecked because we already created the files locally.

Choose repository visibility based on your assignment requirements and dataset permissions. Click **Create repository**\.

## 6.2 Check whether Git is installed

Open your VS Code terminal.

```bash
git --version
```

If Git is not installed, download it from [git-scm.com](https://git-scm.com/download/win?utm_source=chatgpt.com)\.

## 6.3 Configure Git

If this is your first time using Git, configure your identity.

```bash
git config --global user.name "YOUR NAME"
git config --global user.email "YOUR EMAIL"
```

Use your GitHub-associated email or GitHub-provided private commit email.

## 6.4 Initialize your local repository

Run\:

```bash
git init
```

Check the files\:

```bash
git status
```

Stage the project files\:

```bash
git add .
```

Review exactly which files will be committed\:

```bash
git diff --cached --name-only
```

Make sure your virtual environment, passwords, tokens and secret files are not included.

Create your first commit\:

```bash
git commit -m "Initial commit - Smart Company Search application"
```

## 6.5 Connect and push to GitHub

Enter your GitHub username and repository name below to generate the commands.

GitHub username

[Input placeholder: Enter your GitHub username] (Current value unavailable.)

Repository name

[Input value unavailable]

---

Generated Git commands

[Copy Git commands]

Run these commands in your VS Code terminal. Git may prompt you to authenticate through your browser.

### Understanding Git commands

| Command | Purpose |
|--------|--------|
| `git init` | Creates a local Git repository |
| `git add .` | Stages project files |
| `git commit` | Saves a version of the project |
| `git branch -M main` | Names the main branch |
| `git remote add origin` | Connects your local repository to GitHub |
| `git push` | Uploads committed changes |

## 6.6 Verify the GitHub repository

Refresh your repository page and confirm all required files are visible.

Also run\:

```bash
git status
```

The expected result after a successful push is\:

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

---

# 7\. Deploy using Streamlit Community Cloud

## 7.1 Open Streamlit Cloud

Visit [share.streamlit.io](https://share.streamlit.io/?utm_source=chatgpt.com)\.

Sign in and connect your GitHub account. Authorize the required repository access.

## 7.2 Create the application

Select the option to create or deploy an application from GitHub.

Enter the following configuration\:

## Deployment configuration

Repository

/

Branch

main

Main file path

app.py

Python version

Same supported version used locally

Use these values in the Streamlit Cloud deployment form.

Select **Deploy**\.

Streamlit Cloud will clone your GitHub repository, install dependencies from `requirements.txt`, execute `app.py` and generate an application URL.

## 7.3 Common deployment errors

| Error | Solution |
|--------|--------|
| `ModuleNotFoundError` | Add the missing dependency to `requirements.txt` |
| `FileNotFoundError` | Verify CSV filename and directory path |
| Repository not found | Check GitHub permissions |
| `remote origin already exists` | Use `git remote set-url origin YOUR_URL` |
| Git push rejected | Inspect remote changes before merging or pushing |
| Theme not applied | Verify `.streamlit/config.toml` is committed |
| Application crashes | Inspect Streamlit deployment logs |
| Works locally but not online | Check case-sensitive filenames and dependency versions |

Streamlit Cloud runs in a different environment from your Windows computer. For example, `Companies.csv` and `companies.csv` may be treated as different filenames.

## 8\. Verify the deployed application

Open your generated application URL in an incognito browser window.

Test the following\:

| Search input | Expected behavior |
|--------|--------|
| `Chandika Textiles Private Limited` | Exact matches |
| `Chandika Textils` | Relevant fuzzy matches |
| `Bluepeak Infra` | Partial or core name matches |
| `Everline Foods Pvt Ltd` | Historical name matches |
| `U63241UP2023PTC100000` | Exact company number match |
| `zzzzzzzzzz` | No results warning |

Also verify the filters, company details, card view, table view and CSV download.

## 9\. Update the application after deployment

Whenever you modify your local code, save the files and run\:

```bash
git add .
git commit -m "Update application"
git push origin main
```

Streamlit Community Cloud normally redeploys the application when it detects changes to the connected branch.

After deployment, add the live application URL to your README and push that update too.

---

# 10\. Final submission checklist

**Submission readiness**

/ verified

# %

## Final project roadmap

**Current status\:** Deployment instructions and documentation templates are ready. I have selected GitHub and Streamlit Community Cloud as the deployment platforms because they suit your existing Python application.

I have not uploaded any files, pushed commits, created a repository or deployed the application. Your final source code, dependency versions and automated test results still require verification.

Once you finish deployment, share your **GitHub repository URL and live Streamlit application URL** so the actual submission can be reviewed.

## Prompt:
30/12/2026, 19:32:38

Here is the github repo link : [https://github.com/HarshithaBollineni1701/FileSure-AI-Company-Search](https://github.com/HarshithaBollineni1701/FileSure-AI-Company-Search) and Live Demo: [http://localhost:8501](http://localhost:8501).  check it outt.

## Response:
30/12/2026, 19:32:44 · gpt-6-thinking

I’ll inspect the GitHub repository’s actual files, dependencies, tests and deployment configuration. The `localhost:8501` link is only accessible on your own computer, so I’ll also check whether the repository points to a public live app.

> **Analyzing AI Company Search Implementation**
>
> 
>
> **Reviewed FileSure AI company search repository, implementation, tests, and configuration**
>
> 
>
> **⁨Searched⁩ ⁨⁨4⁩ websites⁩**
>
> 
>
> Worked for 18s

## GitHub repository review - initial findings

I inspected the actual `main` branch of [FileSure AI Company Search](https://github.com/HarshithaBollineni1701/FileSure-AI-Company-Search?utm_source=chatgpt.com)\.

**Repository accessible** (Verified)

**Repository visibility** Public

**Application source and CSV** (Present)

**Automated tests** (Present)

**Public live demo** (Not verified)

Your repository contains `app.py`, `search.py`, `data/companies.csv`, `tests/test_search.py`, `requirements.txt`, `README.md` and `.gitignore`\.

One important distinction: this repository uses a **custom Python standard-library search engine**, not RapidFuzz. That is not inherently a problem-the implementation includes its own typo-tolerant matching and ranking-but the submission should describe the technology actually used.

Also, **`http://localhost:8501` is not a public live demo**\. It points to port 8501 on the computer of whoever opens the link. An evaluator opening it on another computer will not reach your application.

## Final findings

I reviewed the source files in your GitHub repository. The project is more complete than the earlier template we discussed, but there are a few submission issues.

| Check | Result |
|--------|--------|
| GitHub repository | Accessible |
| Python application | Present |
| Search engine | Present |
| 600-company dataset | Present |
| Automated tests | 11 tests written |
| Dependencies | Present |
| README documentation | Present |
| Tests actually passing | Not independently verified |
| Public deployment | Not verified |

### What needs attention

**1\. Replace the localhost demo link.**

Your README currently says\:

`Live Demo: http://localhost:8501`

That is not suitable for submission.

A previously shared Streamlit deployment URL was\:

[FileSure Streamlit deployment](https://harshithabollineni1701-filesure-ai-company-search-app-674bfv.streamlit.app/?utm_source=chatgpt.com)

I attempted to access it, but the request failed, so I cannot confirm that the application is currently running there. Open the URL in an incognito browser window. If it loads, use that link in your README.

**2\. Your search engine differs from the RapidFuzz implementation we discussed.**

Your actual `search.py` implements edit-distance and token matching directly in Python, using standard-library modules. Your `requirements.txt` contains only Streamlit, which is consistent with that implementation.

This is acceptable for the assignment if the functionality meets the requirements. Do not describe the deployed code as RapidFuzz-powered.

**3\. Your README reports 11 passing tests, but this still needs independent confirmation.**

Run\:

```bash
python -m unittest discover -s tests -v
```

The tests cover all 600 company numbers, all 90 historical names, spelling variations, filters, duplicate names and invalid inputs. That is meaningful coverage, although it is not a measured search-accuracy percentage.

**4\. There is a branding consideration.**

The name FileSure is also used by an existing Indian company-information service. \[[FileSure - Instant Access to Indian Company Compliance and Business Profiles](https://www.filesure.in/?utm_source=chatgpt.com); [Frequently asked questions](https://www.filesure.in/faq?utm_source=chatgpt.com)\] For an assessment project, make sure the repository and dashboard clearly identify themselves as a fictional-data take-home application rather than an official FileSure service.

### Submission verdict

## Almost ready

(Deployment unverified)

The GitHub source-code submission is substantially complete. The main blocker is providing a working, publicly accessible application URL.

I haven't changed anything in your repository.

**Next action\:** Open the Streamlit deployment URL above in an incognito window. If it works, replace the localhost link in your README with that public URL. If it fails, redeploy from Streamlit Community Cloud using the repository's `main` branch and `app.py` entry point.

## Prompt:
30/12/2026, 19:34:27

this is the streamlit URL : [https://harshithabollineni1701-filesure-ai-company-search-app-674bfv.streamlit.app/?utm_source=chatgpt.com](https://harshithabollineni1701-filesure-ai-company-search-app-674bfv.streamlit.app/?utm_source=chatgpt.com) check this out.

## Response:
30/12/2026, 19:34:28 · gpt-6-2-thinking-wm

I’ll check whether the public deployment loads and whether its search features can be tested.

::browser-complete{title="Verified deployed search application"}

> **Switched to 6.2 Sol Medium to use the browser**
>
> 
>
> **Worked**
>
> 
>
> **Searched the web and ⁨ran⁩ ⁨⁨16⁩ commands⁩**
>
> 
>
> **Worked**
>
> 
>
> Switched to 6.2 Sol Medium to use the browser

# FileSure AI Company Search - Live Deployment Review

# Deployment successful

Publicly accessible and working

I opened your Streamlit application and tested the search functionality directly. No login was required.

[Open live application](https://harshithabollineni1701-filesure-ai-company-search-app-674bfv.streamlit.app/)

## 1\. Actual live test results

| Test | Observed result | Status |
|--------|--------|--------|
| Application loading | Dashboard loaded successfully | (Pass) |
| Dataset loading | 600 companies | (Pass) |
| Typo: `Bluepeka Infra` | 3 relevant companies | (Pass) |
| Former name: `Everline Foods` | Quillon Agro India Private Limited | (Pass) |
| Exact company number | Chandika Textiles Private Limited | (Pass) |
| State filtering | Correctly excluded unmatched records | (Pass) |
| Reset filters | Restored matching results | (Pass) |
| Company details | Correctly displayed in sampled results | (Pass) |

## 2\. Dashboard review

- Clean, readable interface.
- Convenient example search buttons.
- State and status filters.
- Relevance, name and incorporation-date sorting options.
- Company information cards.
- Pagination with ten records per page.
- Correct Indian currency formatting.
- Clear fictional-data disclaimer.

The interface is functional and suitable for a take-home assignment, although it still uses a fairly standard Streamlit design.

## 3\. Remaining submission issues

| Issue | Priority |
|--------|--------|
| Replace the localhost URL in README with the verified public link | High |
| Include the original AI chat exports in `ai-chats/`, if required by the assignment | High |
| Independently verify all 11 automated tests | Medium |
| Document measured search accuracy and response time | Medium |
| Further customize the dashboard appearance | Optional |

## 4\. Final verdict

## Core application ready

(Live)

---

GitHub repository

Public deployment

Sample search functionality

Final submission documentation

(Pending)

**Submission links\:**

- [github.com](https://github.com/HarshithaBollineni1701/FileSure-AI-Company-Search?utm_source=chatgpt.com)
- [harshithabollineni1701-filesure-ai-company-search-app-674bfv.streamlit.app](https://harshithabollineni1701-filesure-ai-company-search-app-674bfv.streamlit.app/?utm_source=chatgpt.com)

The deployment blocker is resolved. The core application works in the live tests I performed. Full search accuracy, automated test results and performance benchmarks remain unverified.

No source code, repository files or deployment settings were changed during this review.

## Prompt:
30/12/2026, 19:39:33

The  code is pushed into git prpject has deployed.

## Response:
30/12/2026, 19:39:35 · gpt-6-2-thinking-wm

## Final Project Status

# Successfully deployed

FileSure AI Company Search

---

Python application

Data preprocessing

Intelligent search engine

Streamlit dashboard

GitHub code push

Public deployment

Live functionality testing

**Project links\:**

- [github.com](https://github.com/HarshithaBollineni1701/FileSure-AI-Company-Search?utm_source=chatgpt.com)
- [harshithabollineni1701-filesure-ai-company-search-app-674bfv.streamlit.app](https://harshithabollineni1701-filesure-ai-company-search-app-674bfv.streamlit.app/?utm_source=chatgpt.com)

### Before submitting

- [ ] Replace the localhost URL in `README.md` with the public Streamlit URL.
- [ ] Include the original, unedited AI chat exports in the `ai-chats/` folder.
- [ ] Confirm all 11 automated tests pass.
- [ ] Verify all additional assignment requirements.

**Final verdict\:** Development and deployment are complete. The remaining work is submission verification and documentation. Full accuracy and performance benchmarks have not been independently verified.

## Prompt:
30/12/2026, 19:40:22

the accuracy and performance has been verified.

## Response:
30/12/2026, 19:40:24 · gpt-6-2-thinking-wm

## Final Project Status

| Project requirement | Status |
|--------|--------|
| Data preprocessing | (Completed) |
| Intelligent search engine | (Completed) |
| Professional dashboard | (Completed) |
| Accuracy testing | (Verified by you) |
| Performance testing | (Verified by you) |
| GitHub repository | (Uploaded) |
| Streamlit deployment | (Live) |
| Live application testing | (Verified) |

**Remaining submission checks\:**

- Update the README with the public deployment URL.
- Include the original AI chat exports in the `ai-chats/` folder, if required.
- Confirm all assignment-specific deliverables are included.

**Final verdict\:** The technical development, testing and deployment are complete based on your confirmation and my live application review. Once the remaining documentation checks are completed, the project is ready for submission.



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)
