# Part 4 – LLM-Powered Structured Insight & Retrieval Feature

## Student Information

**Project Title:** Meesho Customer Support Assistant using Ollama and RAG

---

# Project Overview

This project demonstrates two LLM-powered pipelines:

1. **Structured Information Extraction with Schema Validation**
2. **Retrieval-Augmented Generation (RAG)**

The project uses the **Llama 3.2** model running locally through **Ollama**. No paid API or cloud-based LLM service is required.

---

# Tools and Technologies

* Python
* Ollama
* Llama 3.2 (Local LLM)
* Pydantic
* LangChain
* Sentence Transformers
* FAISS

---

# Part 1 – Structured Information Extraction

## Objective

The objective of this task is to convert unstructured customer complaints into structured information using a Large Language Model.

The extracted information includes:

* Category
* Urgency
* Summary

---

## Dataset

A dataset named **support_tickets.json** was created containing **15 customer support tickets** related to Meesho orders.

Example issues include:

* Wrong product received
* Wrong colour delivered
* Damaged product
* Missing item
* Refund delay
* Payment issue
* Delivery delay
* Address update request
* Exchange request
* Cancellation request

---

## Prompt Design

The LLM was instructed to act as a **Meesho Customer Support Analyst**.

The prompt instructed the model to extract:

* Category
* Urgency
* Summary

The prompt also restricted the allowed category and urgency values and instructed the model to return JSON.

---

## Schema Validation

A Pydantic schema named **TicketSchema** validates every response.

Fields:

* category
* urgency
* summary

Validation ensures:

* Correct data types
* Allowed category values
* Allowed urgency values

Only validated records are stored in **results.json**.

---

## Validation Failure Demonstration

A malformed fixture was intentionally created.

Fixture:

```json
{
  "category": "Wrong Item",
  "urgency": "Urgent",
  "summary": 123
}
```

### Validation Result

The schema rejected the fixture because:

* "Wrong Item" is not an allowed category.
* "Urgent" is not an allowed urgency value.
* Summary must be a string but an integer was provided.

The invalid record was rejected and was not added to the final results.

---

# Part 2 – Retrieval-Augmented Generation (RAG)

## Objective

The objective is to answer customer questions using company policy documents instead of relying only on the language model's internal knowledge.

---

## Documents

Five policy documents were created:

* return_policy.txt
* exchange_policy.txt
* refund_policy.txt
* delivery_policy.txt
* payment_policy.txt

The combined size of these documents exceeds **2,000 words**.

---

## Chunking

Documents are split into smaller chunks using:

**RecursiveCharacterTextSplitter**

This improves retrieval accuracy.

---

## Embedding Model

Embedding Model:

**sentence-transformers/all-MiniLM-L6-v2**

Reason:

This model is lightweight, free, fast, and provides good semantic embeddings suitable for small RAG applications.

---

## Vector Store

Vector Store:

**FAISS**

Reason:

FAISS is fast, lightweight, open source, and works well for similarity search on local machines.

---

## Large Language Model

LLM:

**Llama 3.2**

Reason:

Llama 3.2 runs locally using Ollama, requires no paid API, and is suitable for offline experimentation.

---

## RAG Workflow

1. Load policy documents.
2. Split documents into chunks.
3. Generate embeddings.
4. Store embeddings in FAISS.
5. Accept a user question.
6. Retrieve the most relevant document chunks.
7. Send the retrieved context to Llama 3.2.
8. Generate a grounded answer.

---

# Example Queries

### Query 1

How many days do I have to exchange a product?

The system retrieved the exchange policy and generated an answer using the retrieved document.

---

### Query 2

How long does a refund take?

The system searched the refund policy before generating the response.

---

### Query 3

Can I change my delivery address?

The retrieval step searched the delivery policy and generated the answer using the available context.

---

### Query 4

What payment methods are accepted?

The payment policy document was retrieved before answering.

---

### Query 5

Can I cancel my order after it is shipped?

The system searched the available documents and generated an answer based only on the retrieved information.

---

# Project Structure

```
PART_4/
│
├── extraction.py
├── schema.py
├── support_tickets.json
├── results.json
├── malformed_fixture.json
├── validate_fixture.py
├── rag.py
├── requirements.txt
├── README.md
│
└── documents/
    ├── return_policy.txt
    ├── exchange_policy.txt
    ├── refund_policy.txt
    ├── delivery_policy.txt
    └── payment_policy.txt
```

---

# Environment Variables

No API keys are required.

The project uses a locally installed Ollama model.

Model:

```
llama3.2:latest
```

---

# How to Run

Install the required packages:

```
pip install -r requirements.txt
```

Run Structured Extraction:

```
python extraction.py
```

Run Validation Demo:

```
python validate_fixture.py
```

Run the RAG Pipeline:

```
python rag.py
```

---

# Conclusion

This project demonstrates how Large Language Models can be used for structured information extraction and Retrieval-Augmented Generation. Schema validation using Pydantic ensures reliable structured outputs, while the RAG pipeline retrieves relevant policy information before generating answers, resulting in responses grounded in the available documents.
