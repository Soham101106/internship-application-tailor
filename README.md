# INTERNSHIP APPLICATION TAILOR
### A Retrieval-Augmented Generation (RAG) System for Intelligent Job Application Personalization

**An AI-powered career assistant that understands your technical experience, retrieves relevant projects, and generates evidence-backed, job-specific application materials.**

---

## 1. Project Overview

Internship Application Tailor is an AI-powered application designed to personalize the internship and job application process using Large Language Models (LLMs), semantic search, embeddings, vector databases, and Retrieval-Augmented Generation (RAG).

The system accepts a job description and searches a personal career knowledge base containing project documentation, resumes, technical skills, certifications, course notes, and other professional information.

Based on the retrieved information, it identifies relevant projects, analyzes skill requirements, generates ATS-friendly resume bullets, identifies skill gaps, and creates a tailored cover note.

Unlike conventional AI resume generators, this system prioritizes factual accuracy and evidence-based generation. Every generated project recommendation must be supported by retrieved information from the knowledge base.

### Core Objective

Build an intelligent application assistant that understands both sides of the application process:

- What an employer is looking for.
- What the applicant has actually built, learned, and accomplished.

The system connects these two through semantic retrieval and grounded AI generation.

---

## 2. Problem Statement

Applying for multiple internships requires repeatedly analyzing job descriptions, identifying relevant projects, modifying resume content, and writing personalized application messages.

Generic AI resume tools often produce repetitive descriptions, overlook relevant projects, or generate unsupported claims.

This project addresses these problems through a personalized RAG architecture that retrieves relevant professional information before generating recommendations.

### Proposed Solution

The user pastes a job description.

The system:

1. Extracts technical and non-technical requirements.
2. Converts requirements into semantic search queries.
3. Retrieves relevant information from the applicant's knowledge base.
4. Ranks retrieved information based on relevance.
5. Identifies the most suitable projects.
6. Generates tailored resume bullets.
7. Identifies missing or insufficiently supported skills.
8. Generates a personalized cover note.
9. Provides source citations for generated claims.
10. Rejects unsupported claims rather than inventing experience.

---

## 3. Key Features

### 3.1 Job Description Analysis
- Extract required technical skills.
- Identify preferred qualifications.
- Identify tools, frameworks, and technologies.
- Detect experience requirements.
- Separate mandatory and optional requirements.

### 3.2 Intelligent Project Matching
- Semantic similarity-based retrieval.
- Match job requirements against project documentation.
- Retrieve relevant project descriptions and technical implementations.
- Rank projects by relevance.
- Explain why each project matches the role.

### 3.3 AI Resume Bullet Generator
- Generate role-specific resume bullets.
- Highlight relevant technologies.
- Focus on implementation and technical contributions.
- Use ATS-friendly language.
- Avoid unsupported achievements and fabricated metrics.

### 3.4 Skill Gap Analysis
- Identify skills requested by employers.
- Compare them against documented experience.
- Distinguish missing skills from skills that are simply undocumented.
- Recommend learning priorities based on recurring job requirements.

### 3.5 Personalized Cover Note
- Generate a short, role-specific cover note.
- Highlight the most relevant experience.
- Maintain a professional tone.
- Ground statements in retrieved evidence.

### 3.6 Evidence-Based Generation
- Attach source references to generated resume bullets.
- Track the original document and chunk associated with each claim.
- Implement a similarity threshold.
- Return an insufficient-evidence response when information is unavailable.

### 3.7 API Usage and Cost Monitoring
- Track input and output tokens.
- Calculate API cost per application.
- Maintain usage logs.
- Handle API errors and rate limits.
- Implement exponential backoff and retry mechanisms.

---

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.11 |
| LLM | OpenAI API |
| Embedding Model | Sentence Transformers |
| Vector Database | ChromaDB |
| Numerical Computing | NumPy |
| Data Validation | Pydantic |
| API Reliability | Tenacity |
| Token Counting | tiktoken |
| Document Processing | Python document-processing libraries |
| Re-ranking | Sentence Transformers Cross-Encoder |
| Frontend | Streamlit |
| Data Handling | Pandas |
| Environment Management | Python venv |
| Configuration | python-dotenv |
| Version Control | Git and GitHub |

---

## 5. System Architecture

The application follows a Retrieval-Augmented Generation architecture.

### High-Level Workflow

```text
                 USER
                   |
                   v
          Paste Job Description
                   |
                   v
          Job Requirement Extraction
                   |
                   v
             Query Creation
                   |
                   v
           Generate Embeddings
                   |
                   v
           Chroma Vector Database
                   |
                   v
             Top-20 Retrieval
                   |
                   v
           Cross-Encoder Ranking
                   |
                   v
              Top-5 Chunks
                   |
                   v
            Context Construction
                   |
                   v
               LLM API
                   |
                   v
          Structured JSON Output
                   |
                   v
          Pydantic Validation
                   |
                   v
          Evidence Verification
                   |
                   v
          Final Tailored Response
                   |
                   v
            STREAMLIT UI
```

### Knowledge Base Pipeline

```text
Resume
Project READMEs
Source Documentation
Certifications
Course Notes
Past Applications
       |
       v
 Document Ingestion
       |
       v
 Text Extraction
       |
       v
 Document Chunking
       |
       v
 Metadata Assignment
       |
       v
 Embedding Generation
       |
       v
 ChromaDB Storage
```

---

## 6. Knowledge Base

The system will maintain a centralized professional knowledge base.

### Initial Project Sources

| Project | Relevant Information |
|---|---|
| CELESTYX | Portfolio architecture and development |
| Planet Atlas | RAG, embeddings, retrieval and LLM integration |
| Planet Echo | AI-powered voice journaling |
| Vayu Mitra | Python, XGBoost, Machine Learning and FastAPI |
| EcoMart | MERN stack and full-stack development |
| Smart Resume Parser | Resume processing and AI |
| Other Projects | Technical documentation and implementation details |

Additional information sources:

- Resume and professional profile.
- Technical skills.
- Certifications.
- Course documentation.
- Learning notes.
- Past internship applications.

Each document will contain metadata such as:

- `source_file`
- `project`
- `type`
- `chunk_id`
- `chunking_strategy`

The knowledge base will distinguish completed implementations, work in progress, and planned features.

---

## 7. Retrieval and Embedding Strategy

The project will implement semantic retrieval using vector embeddings.

### Embeddings

Documents and job descriptions will be transformed into numerical vector representations.

These vectors capture semantic information and allow the system to identify relevant content even when exact keywords differ.

### Cosine Similarity

Cosine similarity will measure the similarity between two embedding vectors.

The mathematical formula:

\[
\text{Cosine Similarity}(A,B)=
\frac{A\cdot B}{||A||\,||B||}
\]

The initial similarity calculation will be implemented manually using NumPy without relying on a dedicated similarity library.

### Vector Database

ChromaDB will store embeddings alongside document chunks and metadata.

The retrieval engine will support:

- Top-K retrieval.
- Metadata filtering.
- Similarity score inspection.
- Project-specific retrieval.
- Source tracking.

---

## 8. Chunking Experiments

Three chunking strategies will be implemented and evaluated.

| Version | Strategy | Configuration |
|---|---|---|
| V1 | Fixed-size chunking | 500 tokens |
| V2 | Small chunks with overlap | 200 tokens with overlap |
| V3 | Semantic/document structure | README heading-based splitting |

The objective is to identify which chunking approach retrieves the most relevant information for different job descriptions.

All three strategies will be evaluated using the same test dataset.

---

## 9. Re-ranking Strategy

The initial retrieval engine will retrieve the top 20 candidate chunks.

A Cross-Encoder will then evaluate the relevance between the job description and each retrieved chunk.

Model:

`cross-encoder/ms-marco-MiniLM-L-6-v2`

The system will retain the top 5 chunks for final context construction.

Retrieval performance will be compared before and after re-ranking.

---

## 10. Structured AI Output

The final response will follow a validated JSON schema.

Example structure:

```json
{
  "required_skills": [
    "Python",
    "Machine Learning",
    "FastAPI"
  ],
  "matched_projects": [
    {
      "name": "Vayu Mitra",
      "why_relevant": "Relevant ML implementation experience.",
      "tailored_bullet": "Developed a machine learning system...",
      "sources": ["chunk_001", "chunk_002"]
    }
  ],
  "skill_gaps": [
    {
      "skill": "Kubernetes",
      "status": "not_documented"
    }
  ],
  "cover_note": "..."
}
```

Pydantic will validate the generated output.

Invalid responses will trigger a controlled retry mechanism that provides validation errors to the model.

Every generated claim must be supported by the retrieved evidence.

---

## 11. Reliability and Error Handling

The application will implement:

- Exponential backoff using Tenacity.
- API timeout handling.
- Rate-limit handling.
- Invalid JSON recovery.
- Pydantic validation retries.
- Embedding failure handling.
- Empty retrieval handling.
- Similarity threshold checks.

The system will also be tested using batch processing with multiple job descriptions.

---

## 12. Token and Cost Monitoring

API usage will be tracked for each application.

Metrics:

- Input tokens.
- Output tokens.
- Total tokens.
- Embedding usage.
- Model name.
- API cost.
- Processing duration.
- Retry count.

Cost calculation:

\[
\text{Total Cost} =
\frac{\text{Input Tokens}\times\text{Input Price}}{1,000,000}
+
\frac{\text{Output Tokens}\times\text{Output Price}}{1,000,000}
\]

Actual pricing will be configured according to the selected API model.

---

## 13. Evaluation Framework

The system will use a manually verified evaluation dataset containing 20–30 questions and relevant source chunk labels.

### Retrieval Evaluation

**Hit Rate@K**

Measures whether at least one relevant document appears in the top K retrieved results.

**Mean Reciprocal Rank (MRR)**

Measures how highly the first relevant result appears in the retrieval ranking.

### Generation Evaluation

- Claim-to-source consistency.
- Citation correctness.
- Unsupported claim detection.
- Skill gap accuracy.
- Unanswerable question handling.

### Experimental Comparison

| Experiment | Hit Rate@5 | MRR |
|---|---|---|
| Fixed 500-token chunks | TBD | TBD |
| 200-token chunks with overlap | TBD | TBD |
| Heading-based chunking | TBD | TBD |
| Best chunking without reranking | TBD | TBD |
| Best chunking with reranking | TBD | TBD |

All values will be populated using actual evaluation results.

---

## 14. Development Roadmap

| Phase | Description | Status |
|---|---|---|
| 1 | Python environment and API integration | Not Started |
| 2 | Token tracking and API cost calculation | Not Started |
| 3 | Document ingestion and preprocessing | Not Started |
| 4 | Chunking strategies and embeddings | Not Started |
| 5 | ChromaDB integration | Not Started |
| 6 | NumPy cosine similarity and retrieval | Not Started |
| 7 | RAG generation and source citations | Not Started |
| 8 | Pydantic validation and retries | Not Started |
| 9 | Retrieval and generation evaluation | Not Started |
| 10 | Cross-Encoder re-ranking | Not Started |
| 11 | Streamlit frontend | Not Started |
| 12 | Testing, optimization and deployment | Not Started |

---

## 15. Planned Project Structure

```text
internship-application-tailor/
│
├── data/
│   ├── raw/
│   │   ├── projects/
│   │   ├── resume/
│   │   ├── certifications/
│   │   └── notes/
│   │
│   └── processed/
│
├── embeddings/
├── vectorstore/
│
├── src/
│   ├── ingestion/
│   │   ├── document_loader.py
│   │   ├── chunker.py
│   │   └── embedder.py
│   │
│   ├── retrieval/
│   │   ├── retriever.py
│   │   ├── similarity.py
│   │   └── reranker.py
│   │
│   ├── generation/
│   │   ├── llm.py
│   │   ├── prompts.py
│   │   └── schemas.py
│   │
│   ├── evaluation/
│   │   ├── dataset.py
│   │   ├── metrics.py
│   │   └── evaluate.py
│   │
│   └── utils/
│       ├── config.py
│       ├── cost_tracker.py
│       └── retry.py
│
├── app/
│   └── streamlit_app.py
│
├── tests/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 16. Learning Objectives

This project is also intended as a practical learning journey through modern AI engineering.

By completing it, the developer will gain hands-on experience with:

1. LLM APIs and API authentication.
2. API pricing and token economics.
3. Prompt engineering.
4. Structured output generation.
5. Pydantic and data validation.
6. Tokenization and context windows.
7. Temperature and generation parameters.
8. Retry mechanisms and rate limits.
9. Text embeddings.
10. Cosine similarity and vector mathematics.
11. Vector databases.
12. Document preprocessing and chunking.
13. Retrieval-Augmented Generation.
14. Metadata filtering.
15. Cross-Encoder re-ranking.
16. Retrieval evaluation metrics.
17. Hallucination prevention and source attribution.
18. Building and deploying AI applications.

Each concept will be studied and implemented before moving to the next stage.

---

## 17. Future Enhancements

Potential extensions after the core system is completed:

- Resume version management.
- Application history and tracking.
- Job description comparison.
- Skill demand analytics across multiple job descriptions.
- Personalized learning recommendations.
- LinkedIn job description integration.
- Resume PDF export.
- Multiple resume profiles for different job categories.
- Interview preparation based on the selected job description.

---

## 18. Expected Outcome

The final deliverable will be a functional, evaluated, RAG-powered internship application assistant.

It will demonstrate the ability to build an end-to-end AI application incorporating:

- LLM integration.
- Semantic search.
- Embedding-based retrieval.
- Vector databases.
- RAG pipelines.
- Structured output validation.
- API reliability.
- Evaluation metrics.
- Re-ranking.
- Frontend integration.

The project will emphasize measurable retrieval quality, evidence-backed generation, and responsible AI application development rather than simply demonstrating an LLM API call.

---

**Project Name:** Internship Application Tailor  
**Category:** Artificial Intelligence / Machine Learning / Generative AI  
**Architecture:** Retrieval-Augmented Generation (RAG)  
**Primary Language:** Python  
**Interface:** Streamlit  
**Development Status:** Planning and Initial Setup

*Built as a practical exploration of modern AI engineering and intelligent career assistance.*
