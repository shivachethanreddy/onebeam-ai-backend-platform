# OneBeam Mini — AI-Native Backend Platform (Base44-Inspired)

This project is a minimal, production-style backend platform inspired by Base44.
It demonstrates how AI agents, backend infrastructure, and realtime systems can safely work together to build automation workflows.

This repository was built as part of the **Backend Platform Engineer Internship Task — TheAISignal**.

---

#  Overview

The goal of this project is to implement a **mini AI-native backend platform** where users can:

* Authenticate securely
* Manage tasks with strict permissions
* Describe workflows in natural language
* Preview AI-generated workflows safely
* Execute workflows that modify backend data
* Receive realtime updates when automation runs
* Use the platform through a simple SDK

The focus of this assignment is **architecture, safety, and system design** — not UI polish or infrastructure.

---

# High Level Architecture

```
Client (Swagger / SDK / CLI)
            │
            ▼
    FastAPI Backend (ASGI)
            │
 ┌──────────┼──────────┐
 │          │          │
 ▼          ▼          ▼
Auth     Entities   Workflows
(JWT)    + ACL      + AI Builder
            │
            ▼
     Workflow Engine
            │
            ▼
      Realtime Hub
    (WebSocket Events)
```

---

#  Authentication & Sessions

Implemented a full JWT-based authentication pipeline.

Features:

* Email/password signup & login
* Secure JWT token creation
* Centralized authentication dependency
* Swagger Bearer token integration
* Protected routers by default

This ensures **all entity and workflow operations are user-scoped**.

---

#  Entity & Permission Model

The platform implements a **schema-driven entity system**.

## Supported Entities

### User (built-in)

* id
* email
* hashed_password

### Task

```
id
title
dueDate
status (open | urgent | done)
ownerId
```

### Workflow

```
id
name
trigger
status (draft | active)
createdBy
```

### WorkflowStep

```
id
workflowId
type (ai | action)
config (JSON)
order
```

---

## Access Control (ACL)

Permissions are enforced at the **data layer**:

* Users can only access their own tasks
* All entity APIs require authentication
* Workflows run within user scope
* No “god mode” access exists

This mirrors real BaaS platforms.

---

#  AI Builder Chat (Safety-First Design)

Users can create workflows using natural language:

Example prompt:

> “When a task is overdue, mark it as urgent.”

The system converts this into a workflow using a mocked AI runtime.

---

## Discussion Mode vs Apply Mode

This safety model prevents unintended side-effects.

###  Discussion Mode

AI can:

* Generate workflow proposals
* Return preview

AI cannot:

* Write to database
* Trigger automation

###  Apply Mode

After explicit confirmation:

* Workflow is saved
* Steps are created

This mirrors Base44’s safety model.

---

#  Workflow Execution Engine

The automation engine evaluates triggers and executes steps safely.

Current supported trigger:

```
task.overdue
```

Execution flow:

1. Find overdue tasks
2. Load workflow steps in order
3. Execute steps through entity layer
4. Emit realtime events

All updates go through the **entity store**, never directly to the database.

---

#  Realtime Architecture

Realtime updates are implemented using FastAPI WebSockets.

Features:

* Per-user connection manager
* Multiple sessions per user
* Event broadcasting
* Async workflow execution

Example event:

```json
{
  "type": "task.updated",
  "task": { ... }
}
```

This allows clients to react instantly to automation.

---

#  Developer SDK (TypeScript)

A lightweight SDK is provided to demonstrate developer experience.

Example:

```ts
const client = new OnebeamClient({
  baseUrl: "http://localhost:8000",
  token: JWT
});

await client.createWorkflowFromPrompt(
  "When a task is overdue mark it as urgent",
  { discussionMode: false }
);

client.subscribeToTasks(userId, console.log);
```

---

#  Testing

The backend was tested end-to-end using:

* Swagger API testing
* Automated pytest tests
* WebSocket connection tests

Verified flow:

1. Signup → Login → Authorize
2. Create overdue task
3. Generate workflow via AI
4. Apply workflow
5. Execute workflow
6. Observe realtime updates



The project includes automated backend tests using **pytest** and **httpx**.

### Install test dependencies

```bash
pip install pytest httpx pytest-asyncio
```

---

### Run all tests

From project root:

```bash
pytest
```

You should see tests passing for:

* Authentication flow
* Workflow builder (discussion & apply mode)
* Workflow execution engine
* Realtime WebSocket connection

---

### Run a specific test file

```bash
pytest tests/test_workflows.py
```

---

### Run tests with verbose output

```bash
pytest -v
```

---

#  What I Intentionally Did NOT Build (and Why)

This assignment focuses on **platform architecture**, not infrastructure.

Intentionally excluded:

* Database (used in-memory store)
* Email service (mocked)
* Real LLM APIs (mocked)
* Cloud deployment
* Background workers

These would be the **next steps in production**, but were excluded to prioritize core platform design within the assignment scope.

---

# 🎯 Key Design Goals Achieved

* Clear separation of layers
* Strong permission enforcement
* Safe AI workflow generation
* Event-driven architecture
* Developer-friendly SDK
* Production-style backend structure

---

# ▶️ Running the Project

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

Follow the demo flow described above.

---

#  Final Notes

This project demonstrates how an AI-native backend platform can safely combine:

* AI agents
* Permissions
* Automation
* Realtime updates

within a minimal but production-style architecture.
