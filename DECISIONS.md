# DECISIONS.md

# Architectural Decisions

This document summarizes the key technical decisions made during the development of the AI Product Manager Copilot MVP.

The project is intended as a learning and portfolio project, so some decisions prioritize simplicity and clarity over production-level scalability.

---

## Local LLM with Ollama

**Decision**

Use Ollama with the `mistral:7b` model instead of a hosted API.

**Reason**

* Run the project completely locally
* Avoid API costs during development
* Experiment with local LLM workflows
* Make the project easier to demonstrate without external dependencies

**Trade-off**

Local models are generally less capable than larger cloud-hosted models, but they are sufficient for demonstrating the system architecture.

---

## Local Embeddings

**Decision**

Use `nomic-embed-text` through Ollama for document embeddings.

**Reason**

* Works locally with the existing Ollama setup
* No external embedding API required
* Keeps the entire RAG pipeline self-contained

---

## Retrieval-Augmented Generation (RAG)

**Decision**

Use Retrieval-Augmented Generation instead of prompting the language model directly.

**Reason**

The goal of the project is to answer questions based on provided documents rather than relying on the model's general knowledge.

---

## Separate Index per Document Type

**Decision**

Create an individual vector index for each document type.

Examples:

* Research
* PRD
* Bug Report

**Reason**

A single index worked for small experiments but became less reliable when different document types were added.

Separating indexes makes retrieval more focused and allows different prompts to be used for different domains.

---

## Query-Based Routing

**Decision**

Route based on the user's question rather than the loaded documents.

**Reason**

Early versions selected one document type before the conversation started.

This caused incorrect retrieval whenever users asked about another document.

The current approach classifies each user query and selects the corresponding index dynamically.

---

## Prompt Routing

**Decision**

Use different prompt templates for different document types.

**Reason**

Research papers, Product Requirement Documents, and Bug Reports require different response styles.

Using specialized prompts produces more relevant and structured answers than a single generic prompt.

---

## User Story Generation

**Decision**

Implement User Story generation as an optional follow-up action after answering questions about Product Requirements.

**Reason**

The project focuses on supporting Product Management workflows rather than only answering questions.

Generating User Stories demonstrates how retrieved requirements can be transformed into structured PM artifacts.

---

## Current Scope

The current implementation is intentionally limited to a small MVP.

The focus is on:

* document understanding
* retrieval
* query routing
* structured prompting
* basic PM workflow support

More advanced Product Management features such as feedback clustering, prioritization, roadmap planning, and stakeholder question generation are planned for future iterations.
