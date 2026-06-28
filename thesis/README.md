# 📄 Model-Agnostic AI Document Analyzer & Summarizer

![Status: Prototype](https://img.shields.io/badge/Status-Thesis%20MVP%20Draft-blue)
![Python](https://img.shields.io/badge/Python-3.10%2B-yellow)
![Framework](https://img.shields.io/badge/Framework-Flask%20MVC-green)
![Architecture](https://img.shields.io/badge/Architecture-BYOK%20%7C%20Multi--LLM-orange)

> **Academic Repository** — *WSB Merito University Wrocław (Engineering Project Work)* > **Author:** Talha Kara (Student Index: 97258)  
> **Supervisor:** mgr inż. Przemysław Żarnecki  

---

## 🏛️ Executive Summary & Architectural Vision

This repository contains the prototype implementation of an enterprise-grade, **Model-Agnostic Document Management and Summarization System**. Designed to overcome standard "prompt fatigue", context-window bottlenecks, and data privacy risks encountered in public AI chat interfaces, this software introduces an abstracted processing layer coupled with a **BYOK (Bring Your Own Key)** framework.

## 📐 High-Level System Architecture

```text
+-------------------------------------------------------------------+
|                         CLIENT TIER (GUI)                         |
|   [ Select Provider ]  ->  [ Input BYOK ]  ->  [ Upload PDF/TXT ] |
+---------------------------------+---------------------------------+
                                  | (HTTPS POST / FormData)
                                  v
+-------------------------------------------------------------------+
|                      APPLICATION TIER (MVC)                       |
|                       Python Flask Controller                     |
|                                                                   |
|  +-------------------------------------------------------------+  |
|  |               LLM Abstraction Routing Engine                |  |
|  |  [ Claude 3.5 Sonnet ]  |  [ GPT-4o ]  |  [ Gemini Pro ]    |  |
|  +-----------------------------+-------------------------------+  |
+---------------------------------+---------------------------------+
                                  | (Dynamic API Payload + User Key)
                                  v
+-------------------------------------------------------------------+
|                     EXTERNAL AI PROVIDER TIER                     |
|        Anthropic API   /   OpenAI API   /   Google GenAI          |
+-------------------------------------------------------------------+
```

## 🚀 Core Engineering Features

1. **Polymorphic LLM Routing:** Dynamically routes document parsing requests to different inference models based on user selection without modifying core business logic.
2. **Zero Server-Side Billing (BYOK):** Eliminates centralized API cost overheads by allowing corporate entities to pass their own cryptographic provider keys.
3. **Cognitive Load Reduction:** Pre-engineered system prompts handle document chunking, information retrieval, and summary formatting automatically.
4. **Strict MVC Separation:** Decoupled frontend presentation (`HTML5/Bootstrap 5`) from backend routing logic (`app.py`).

## 📁 Repository Directory Structure

```text
model-agnostic-doc-analyzer/
│
├── templates/
│   └── index.html          # View: Responsive Bootstrap 5 GUI
├── uploads/                # Temporary local storage for parsed binary blobs
├── app.py                  # Controller: Flask Application & Routing Engine
├── requirements.txt        # Python package dependencies
└── README.md               # Project architectural documentation
```

## 🛠️ Installation & Local Deployment (June 2026 Draft)

### Prerequisites
* Python 3.8+ installed on the host machine.
* `pip` package manager.

### Quick Start Guide

1. **Clone the repository:**
   ```bash
   git clone https://github.com/talha-kara/model-agnostic-doc-analyzer.git
   cd model-agnostic-doc-analyzer
   ```

2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute the development server:**
   ```bash
   python app.py
   ```

4. **Access the Web Interface:** Open your browser and navigate to `http://localhost:5000`

---
*Note: This iteration fulfills the Semester 1 thesis concept requirement. Full LLM endpoint bindings and SQLite database migrations will be finalized during the next development phase.*