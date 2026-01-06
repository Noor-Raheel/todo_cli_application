---
id: 1
title: Create Constitution
stage: constitution
date: 2026-01-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: jc
command: /sp.constitution
labels: [constitution,setup,initial]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
---

## Prompt

```
/sp.constitution

Project: The Evolution of Todo — From CLI to Cloud-Native AI Systems

Purpose:
Simulate real-world software evolution using AI-native, spec-driven development. Students act as Product Architects and build a Todo app from a Python CLI to a distributed AI system without manual coding.

Core Principles:
- Spec-driven development before implementation
- AI-generated code only (Claude Code)
- Incremental phase-wise evolution
- Full transparency of specs and prompts
- Clean architecture and reproducibility

Development Standards:
- Workflow: Spec → Plan → Tasks → Implement
- Spec-Kit Plus is mandatory
- No manual boilerplate coding allowed

Phase I Objective:
Build an in-memory Python CLI Todo application as the foundation.

Phase I Functional Requirements:
- Add Task
- Delete Task
- Update Task
- View Task List
- Mark Task Complete/Incomplete

Constraints:
- In-memory storage only
- Python 3.13+
- UV environment
- Claude Code + Spec-Kit Plus

Repository Requirements:
- Constitution file
```

## Response snapshot

Constitution file created with 6 core principles:
1. Spec-Driven Development Before Implementation
2. AI-Generated Code Only (Claude Code)
3. Incremental Phase-Wise Evolution
4. Full Transparency of Specs and Prompts
5. Clean Architecture and Reproducibility
6. Test-First Development

Plus Development Standards, Constraints, and Governance sections.

## Outcome

- ✅ Impact: Initial constitution file created at .specify/memory/constitution.md with project principles and governance
- 🧪 Tests: N/A (documentation)
- 📁 Files: 1 file created (.specify/memory/constitution.md)
- 🔁 Next prompts: Next steps would be to create the initial spec for the CLI Todo app
- 🧠 Reflection: Constitution properly captures the core principles of the project

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin with creating the initial spec for Phase I