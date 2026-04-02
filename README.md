# Semantic Memory Retrieval with Embeddings

## Overview

This example demonstrates how to retrieve relevant information from memory using semantic similarity.

Instead of hardcoding context, the system dynamically selects the most relevant pieces of information based on the user's query.

This approach is widely used in conversational AI systems to simulate memory and personalization.

---

## From Static Memory to Dynamic Retrieval

A naive approach to memory is to include all past information in the prompt.

This is inefficient and often introduces irrelevant data.

Instead, memory can be:

1. Stored as text entries
2. Converted into embeddings
3. Retrieved based on similarity to the current query

---

## How It Works

### 1. Store Memory

Example:

```text id="n3hjpn"
User likes Italian food
User prefers quick meals
User enjoys watching movies
```

---

### 2. Convert to Embeddings

Each memory entry is transformed into a vector representation.

---

### 3. Embed the Query

The user question is also converted into a vector.

---

### 4. Compute Similarity

Cosine similarity is used to compare the query with each memory entry.

---

### 5. Retrieve Relevant Entries

The system selects the most relevant entries based on similarity scores.

---

## Example

Query:

```text id="k61k9p"
What should I eat tonight?
```

Retrieved memory:

```text id="1e0h4c"
User likes Italian food
User often eats pizza on weekends
```

These entries can then be injected into a prompt to guide the model's response.

---

## Libraries Used

* sentence-transformers
* scikit-learn

Embedding model:

```text id="rb8lzn"
all-MiniLM-L6-v2
```

Produces **384-dimensional embeddings**.

---

## Installation

```bash id="vl8s8u"
pip install sentence-transformers scikit-learn
```

---

## Running the Example

```bash id="7p9kmf"
python main.py
```

The script prints the most relevant memory entries for a given query.

---

## Key Idea

Memory in AI systems is not about storing data.

It is about retrieving the **right information at the right time**.

---

## Applications

* conversational agents
* personalized assistants
* recommendation systems
* retrieval-augmented generation (RAG)

---

## References

* Hugging Face
* sentence-transformers
* scikit-learn
