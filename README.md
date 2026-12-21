# AI Team Assistant

An AI-powered Multi-Agent System built with **Python**, **LangChain**, and **Ollama**.

This project uses three specialized AI agents to collaborate on a given task.

## Architecture

```text
          User Task
              |
              v
        Planner Agent
        (Task Planning)
              |
              v
         Worker Agent
        (Task Execution)
              |
              v
        Reviewer Agent
        (Result Review)
              |
              v
         Final Review
```

## Features

- Task planning using AI
- AI-powered task execution
- Automatic result review
- Multi-Agent workflow
- Local LLM integration using Ollama

## Tech Stack

- Python
- LangChain
- LangChain Ollama
- Ollama
- Llama 3.2 (3B)

## Project Structure

```text
ai-team-assistant/
├── main.py
├── prompts.py
├── planner.py
├── worker.py
├── reviewer.py
└── requirements.txt
```

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/AKP15/ai-team-assistant
cd ai-team-assistant
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama Model

Make sure Ollama is installed and running.

```bash
ollama pull llama3.2:3b
```

## Run Project

```bash
python main.py
```

Enter a task when prompted.

**Example:**

```text
Create a simple calculator using Python
```

## Agent Responsibilities

| Agent | Responsibility |
|---|---|
| **Planner Agent** | Breaks the user's task into smaller steps |
| **Worker Agent** | Executes the plan and generates a result |
| **Reviewer Agent** | Reviews the result and provides feedback and suggestions |

## Learning Objectives

This project demonstrates:

- Multi-Agent Architecture
- Agent Responsibilities
- Prompt Engineering
- Agent Communication
- Sequential Workflow
- Local LLM Integration

## Project Status

Basic three-agent workflow implemented.

## Author

Built as part of an AI Engineering project-based learning journey.
