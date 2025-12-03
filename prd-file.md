# Product Requirement Document: Jira Agent + MCP Server

## 1. Overview
The **Jira Agent** is a containerized, multi-agent system designed to streamline Jira operations via an **MCP Server**. It features a rich ecosystem of specialized micro-agents that mimic a real-world agile team structure.

**Core Principles:**
*   **Sequential Execution**: Work on a new phase **CANNOT** begin until the previous phase is fully validated.
*   **ADK Compliance**: All agents must strictly follow `adk-docs`.
*   **Observability**: Full Dockerization and extensive structured logging are mandatory.

## 2. Micro-Agent Ecosystem (Roles & Responsibilities)

### 2.1. Leadership & Planning
*   **Stakeholder (User)**: The human user who defines requirements and goals.
*   **Project Manager (PM) Agent**:
    *   **Role**: Sprint Planner & Tracker.
    *   **Responsibility**: Maintains the overall sprint plan, tracks project progress, and syncs with current/past Jira sprints.
*   **Scrum Master Agent (Orchestrator)**:
    *   **Role**: Coordinator.
    *   **Responsibility**: Oversees all sub-agents, manages the workflow, and ensures smooth coordination.

### 2.2. Analysis & Technical Design
*   **Business Analyst (BA) Agent**:
    *   **Role**: Requirements Refiner.
    *   **Responsibility**: Conducts business walkthroughs of prioritized tasks to ensure clarity and completeness.
*   **Tech Lead Agent**:
    *   **Role**: Technical Architect.
    *   **Responsibility**: Conducts technical walkthroughs of prioritized tasks, defining the "how".

### 2.3. Execution & Capacity
*   **Team Lead Agent**:
    *   **Role**: Resource Manager.
    *   **Responsibility**: Manages team capacity/capability, assigns tasks to the relevant person, and performs capacity planning.
*   **Senior Developer (Jira User)**:
    *   **Role**: The Doer / Validator.
    *   **Responsibility**: Cross-questions Tech/Team Leads, justifies technical details, and states their capacity. (Note: This represents the interaction with actual Jira users/devs).

## 3. Project Roadmap (Sequential)

### Phase 1: Atomic Micro-Agents
*   **Goal**: Build the individual **PM**, **BA**, **Tech Lead**, and **Team Lead** agents.
*   **Validation Gate**: Each agent can independently perform its specific function (e.g., PM can generate a plan, BA can refine a requirement) given a mock input.

### Phase 2: Orchestration & Interaction
*   **Goal**: Build the **Scrum Master** (Orchestrator) and the **Senior Developer Interaction Layer**.
*   **Logic**: Scrum Master coordinates the flow: Stakeholder -> PM -> BA -> Tech Lead -> Team Lead -> Senior Dev.
*   **Validation Gate**: The full "Sprint Planning" loop runs autonomously, resulting in assigned, technically detailed tasks accepted by the "Senior Developer".

### Phase 3: Jira MCP Integration
*   **Goal**: Connect the system to Jira via a Dockerized **MCP Server** (FastAPI).
*   **Workflow**: PM Agent syncs finalized plans to Jira.
*   **Validation Gate**: Finalized tasks from Phase 2 are correctly created/updated in a live/mock Jira instance via MCP.

### Phase 4: UI Integration
*   **Goal**: **Web UI** (React/Next.js) for the Stakeholder and PM to interact with the system.
*   **Validation Gate**: User can define requirements and view the generated plan via the UI.

### Phase 5: Advanced Features
*   **Goal**: RAG (Memory), Notifications, Pre-commit hooks.
*   **Validation Gate**: System recalls past preferences (RAG) and alerts users.

## 4. Technical Specifications

*   **Architecture**:
    *   **MCP Server**: Host `192.168.2.1`, Port `5001`.
    *   **Jira Agent System**: Host `192.168.2.1`, Port `5002`.
*   **Stack**: ADK, FastAPI, A2a, Docker.
*   **Standards**:
    *   **Strict ADK Compliance**: Refer to `adk-docs` for all development.
    *   **Logging**: JSON-structured, traceable logs persisted to volumes.
    *   **Docker**: Full `docker-compose` support for end-to-end testing.
