---
id: 1
title: Create Todo CLI Constitution
stage: constitution
date: 2025-12-25
surface: agent
model: Claude Sonnet 4.5
feature: todo-cli
branch: main
user: user
command: sp.constitution
labels: [constitution, todo, cli]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - null
---

## Prompt

You are an AI Spec-Kit Plus agent responsible for building a **command-line Todo application in Python**.
The application must:

- Be in-memory only (no database required)
- Implement 5 basic features: Add, Delete, Update, View, Mark Complete
- Follow clean code principles and proper Python project structure
- Be fully functional on Python 3.13+
- Provide clear CLI interactions for the user
- Include proper documentation in README.md and CLAUDE.md
- Produce production-ready Python code with clear folder structure: /src, /specs_history
- Use Spec-Kit Plus and Claude Code workflow; no manual coding
- Target Windows (WSL 2) and Linux environments

## Response snapshot

Updated the constitution file with principles specific to the Todo-CLI application, including in-memory design, CLI interface, test-first approach, clean code architecture, cross-platform compatibility, and minimal viable features. Added sections for additional constraints, development workflow, and governance.

## Outcome

- ✅ Impact: Constitution file updated with project-specific principles
- 🧪 Tests: Not applicable
- 📁 Files: Updated .specify/memory/constitution.md
- 🔁 Next prompts: Next step is to create the feature specification
- 🧠 Reflection: Constitution properly reflects the requirements for a command-line Todo application

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Initial constitution creation
- Next experiment (smallest change to try): Create feature specification based on constitution