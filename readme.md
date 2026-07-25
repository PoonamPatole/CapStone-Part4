# IPL LLM-Powered Structured Extraction & Retrieval (RAG) Pipeline

## Project Overview

This project is Part 4 of the AI & Data Analytics Capstone. It demonstrates two complete LLM-powered pipelines:

1. **Structured Information Extraction** using Ollama and Pydantic.
2. **Retrieval-Augmented Generation (RAG)** using LangChain, Sentence Transformers, FAISS, and Ollama.

The project uses IPL (Indian Premier League) data and documents to extract structured insights and answer questions based only on the provided documents.

---


---

# Task 1 – Structured Extraction

## Objective

Convert unstructured IPL match information into validated structured data using an LLM.

## Dataset

* Source: `matches_cleaned.csv`
* Records Processed: First 15 match records

Each record is converted into natural language before being sent to the LLM.

---

## LLM Used

**Model:** Ollama - `llama3.2`

**Reason for Choice:**

* Runs locally without API cost.
* Fast and suitable for structured extraction.
* Easy to integrate with Python.

---

## Prompt Design

The prompt instructs the model to act as an IPL cricket analyst and return only valid JSON containing:

* match_summary
* winning_team
* match_type
* performance

---

## Schema Validation

Pydantic validates every response using the following fields:

* match_summary (String)
* winning_team (String)
* match_type (Allowed values: League, Playoff, Qualifier, Eliminator, Final)
* performance (Allowed values: Excellent, Good, Average, Poor)

Any response not matching the schema is rejected.

---

## Validation Failure Demonstration

A manually created malformed response was tested.

Malformed Fixture:

```json
{
    "match_summary": "Mumbai won the match.",
    "winning_team": "Mumbai Indians",
    "match_type": "league",
    "performance": "Amazing"
}
```

### Detection

Pydantic generated validation errors because:

* `league` is not a valid value (expected `League`)
* `Amazing` is not an allowed performance value

### Handling

The record was rejected, and the validation errors were printed. The invalid data was not added to the final results.

---

## Output

Validated structured data is stored in:

```
results.json
```

---

# Task 2 – Retrieval-Augmented Generation (RAG)

## Objective

Answer IPL-related questions using retrieved document chunks instead of relying only on the LLM's internal knowledge.

---

## Documents Used

Five IPL documents were created:

* history.txt
* rules.txt
* teams.txt
* venues.txt
* tournaments.txt

Combined document size exceeds 2,000 words.

---

## Chunking

Library:

* RecursiveCharacterTextSplitter

Settings:

* Chunk Size: 500
* Chunk Overlap: 50

Reason:

Breaking large documents into smaller chunks improves retrieval accuracy.

---

## Embedding Model

**Model:**

`sentence-transformers/all-MiniLM-L6-v2`

**Reason for Choice:**

* Free
* Lightweight
* Fast
* Produces high-quality semantic embeddings

---

## Vector Store

**FAISS**

Reason:

* Fast similarity search
* Lightweight
* Easy LangChain integration
* Works locally

---

## Retrieval Process

For every user query:

1. Convert query into an embedding.
2. Retrieve the top 2 most similar document chunks.
3. Send the retrieved context to Ollama.
4. Generate a grounded answer using only the retrieved information.

---

## Example Queries

1. Who won the first IPL season?
2. What is the Impact Player rule?
3. How many overseas players are allowed?
4. Which teams have won multiple IPL titles?
5. How does the IPL playoff system work?

For every query, the retrieved document chunks and the generated answer are displayed.

---

# Technologies Used

* Python
* Pandas
* Ollama
* Pydantic
* LangChain
* FAISS
* Sentence Transformers

---

---

# Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Run Structured Extraction

```bash
python extraction.py
```

---

# Run RAG Pipeline

```bash
python rag.py
```

---

# Conclusion

This project demonstrates two complete LLM applications:

* Structured extraction with schema validation using Pydantic.
* Retrieval-Augmented Generation using LangChain, Sentence Transformers, FAISS, and Ollama.

The project successfully validates structured outputs, detects malformed responses, retrieves relevant document chunks, and generates grounded answers based only on the provided IPL knowledge base.
