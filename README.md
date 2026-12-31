# Cold Email Generator

An AI-powered cold email generation application that analyzes job postings, extracts job requirements, retrieves relevant portfolio links, and generates personalized business outreach emails using Large Language Models.

## Features

- Job posting extraction from web URLs
- Automated text cleaning and preprocessing
- Structured job information extraction using LLMs
- Semantic skill matching using ChromaDB
- Relevant portfolio link retrieval
- Personalized cold email generation
- Interactive Streamlit interface

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| GPT-OSS 120B | Large Language Model |
| Groq API | LLM inference |
| LangChain | LLM orchestration and prompt engineering |
| ChromaDB | Vector database and semantic retrieval |
| Streamlit | Interactive user interface |
| Pandas | Portfolio dataset management |
| WebBaseLoader | Web content extraction |
| BeautifulSoup | HTML parsing |
| Regular Expressions | Text preprocessing |
| JSON Output Parser | Structured information extraction |

## System Architecture

```mermaid
flowchart TD
    A[Job Posting URL] --> B[Web Scraping]
    B --> C[Text Cleaning]
    C --> D[LLM-Based Job Extraction]
    D --> E[Extracted Skills and Requirements]
    F[Portfolio CSV] --> G[ChromaDB]
    E --> H[Semantic Skill Matching]
    G --> H
    H --> I[Relevant Portfolio Links]
    E --> J[LLM-Based Email Generation]
    I --> J
    J --> K[Generated Cold Email]
    K --> L[Streamlit Interface]
```

## Project Structure

```text
Cold_Email_Generator/
├── resource/
│   └── my_portfolio.csv
├── main.py
├── chains.py
├── portfolio.py
├── utils.py
├── llma.ipynb
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Module Description

| File | Description |
|---|---|
| main.py | Streamlit application and pipeline integration |
| chains.py | LLM configuration, job extraction and email generation |
| portfolio.py | Portfolio loading and semantic retrieval |
| utils.py | Text cleaning and preprocessing |
| llma.ipynb | Experimental notebook for pipeline development |
| my_portfolio.csv | Sample technology stacks and portfolio links |

## How It Works

1. The user enters a job posting URL.
2. WebBaseLoader extracts content from the webpage.
3. The extracted text is cleaned and preprocessed.
4. The LLM extracts structured job information.
5. Required skills are matched against the portfolio database.
6. Relevant portfolio links are retrieved using ChromaDB.
7. The LLM generates a personalized cold email.
8. The generated email is displayed through Streamlit.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/urujmirza/Cold_Email_Generator.git
cd Cold_Email_Generator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the API key

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key_here
```

Obtain an API key from https://console.groq.com/.

### 4. Run the application

```bash
streamlit run main.py
```

The ChromaDB vector database is generated locally when the application initializes the portfolio.

## Dataset

The project uses a sample portfolio dataset containing technology stacks and corresponding portfolio links for demonstrating semantic retrieval.

The sample links are placeholders and can be replaced with actual project URLs.

## Technical Concepts Demonstrated

- Generative AI
- Large Language Models
- Prompt Engineering
- Retrieval-Augmented Generation
- Semantic Search
- Vector Databases
- Structured Information Extraction
- Web Scraping
- Natural Language Processing

## Limitations

- Web extraction depends on webpage accessibility.
- Email quality depends on extracted job information and LLM performance.
- Portfolio links are based on sample data.
- The application generates emails but does not send them automatically.
- The email prompt uses a predefined business identity.

## Future Enhancements

- Customizable sender and company profiles
- Real-world portfolio integration
- Multiple email tone options
- Improved job extraction and validation
- Email export functionality
- Support for additional LLM providers

## Author

**Uruj Mirza**

MSc Artificial Intelligence and Machine Learning

Jamia Millia Islamia

GitHub: https://github.com/urujmirza
