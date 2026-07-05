# 🤖 Autonomous GenAI Business Intelligence (BI) Data Agent

An advanced, multi-step **Agentic RAG (Retrieval-Augmented Generation)** pipeline that enables non-technical business leaders to query structured 
databases using plain English. Built using **Python, SQLite, and the latest Google GenAI SDK**.

---

## 🎯 Project Overview
Traditional data access requires business stakeholders to rely on data teams to write SQL queries. This project eliminates that friction by building 
an autonomous AI agent that acts as a bridge. 

The agent operates across a deterministic **3-Step Execution Pipeline**:
1. **Natural Language to SQL Translation:** Processes a user's natural language question and compiles a syntactically correct SQLite query 
using `gemini-2.5-flash`.
2. **Deterministic Database Execution:** Runs the compiled query safely against a structured local SQLite database and extracts raw tabular data.
3. **Contextual Narrative Generation:** Merges the original user request, the generated query, and the raw database response to construct a 
polished, executive-level summary.

---

## ⚡ Key Architectural Features
- **Agentic Workflow:** The LLM does not hallucinate answers; it autonomously writes code, waits for database execution, and evaluates results.
- **Modern SDK Integration:** Fully migrated to and leverages the latest production-grade `google-genai` SDK.
- **Fail-Safe Error Handling:** Equipped with robust try-except layers to smoothly catch and explain structure mismatches or missing schema 
constraints without crashing the system.

---

## 🛠️ Technical Stack
- **Language:** Python
- **AI Core:** Google GenAI SDK (`gemini-2.5-flash`)
- **Database Engine:** SQLite3 (Structured Relational Database)
- **Data Engineering:** Pandas (for initialization and structural tracking)
- **Version Control:** Git & GitHub
