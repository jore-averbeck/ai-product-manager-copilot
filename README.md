# AI Product Manager Copilot

An AI-powered Product Management Copilot built with **LlamaIndex** and **Ollama**. The project uses Retrieval-Augmented Generation (RAG) to analyze different types of product-related documents and assist Product Managers with common workflows such as document analysis and User Story generation.

> **Status:** MVP (Work in Progress)

---

## Overview

Product Managers often work with information scattered across multiple document types such as:

* Product Requirement Documents (PRDs)
* Research Papers
* Bug Reports
* User Feedback
* Meeting Notes

This project explores how a local Large Language Model can support Product Managers by automatically understanding documents, routing user questions to the correct knowledge source, and generating structured PM artifacts.

---

## Current Features

### Document Classification

Each document is automatically classified into one of several categories:

* Research
* PRD
* Bug Report
* Feedback (prepared)
* Meeting Notes (prepared)

---

### Multi-Index Retrieval

Instead of storing all documents in a single vector index, the application creates a dedicated vector index for each document type.

Example:

* Research Index
* PRD Index
* Bug Index

This allows queries to be routed only to the relevant documents.

---

### Query Routing

Incoming user questions are classified before retrieval.

Examples:

**Question**

> What are my product requirements?

→ routed to the **PRD index**

**Question**

> What bug do I have?

→ routed to the **Bug index**

**Question**

> What does the research paper say?

→ routed to the **Research index**

---

### Prompt Routing

Each document type uses its own prompt template.

Current prompt modes include:

* Research Analysis
* Product Requirements
* Bug Analysis
* Default Assistant

This allows responses to be tailored to the document domain.

---

### User Story Generation

After analyzing Product Requirements, the Copilot can generate a structured User Story.

Example output:

```text
User Story

As a user,
I want to create teams and invite members,
so that the stated product goal can be achieved.

Acceptance Criteria

- Given...
- When...
- Then...
```

---

## Architecture

```text
Documents
      │
      ▼
Document Classification
      │
      ▼
Build Vector Index per Document Type
      │
      ▼
User Question
      │
      ▼
Query Classification
      │
      ▼
Select Correct Index
      │
      ▼
Retrieve Relevant Context
      │
      ▼
Prompt Routing
      │
      ▼
LLM Response
      │
      ▼
PM Actions
(User Story Generation)
```

---

## Tech Stack

* Python
* LlamaIndex
* Ollama
* Mistral 7B
* Nomic Embed Text
* Local Vector Index
* Retrieval-Augmented Generation (RAG)

---

## Example Workflow

1. Load documents
2. Automatically classify each document
3. Build one vector index per document type
4. Classify the user's question
5. Route the query to the correct index
6. Retrieve relevant context
7. Generate a grounded response
8. Optionally generate a User Story from Product Requirements

---

## Project Goals

This project aims to explore how AI can support Product Managers during their daily work by:

* analyzing product documentation
* retrieving relevant information
* generating structured PM artifacts
* supporting product decision-making

The long-term vision is to evolve this MVP into an AI Product Management Copilot capable of assisting throughout the product lifecycle.

---

## Roadmap

Planned improvements include:

* PM Questions Generator
* User Feedback Analysis
* Feature Prioritization
* PRD Summarization
* Risk Identification
* Roadmap Recommendation
* Support for additional document formats
* Improved retrieval and evaluation pipeline

---

## Running the Project

Create a virtual environment and install the dependencies.

Start Ollama and ensure the required models are available:

* mistral:7b
* nomic-embed-text

Run the application:

```bash
python -m src.main
```

---

