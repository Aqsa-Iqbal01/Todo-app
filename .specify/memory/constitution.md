<!--
Sync Impact Report:
- Version change: [CONSTITUTION_VERSION] → 1.0.0
- Modified principles:
  - [PRINCIPLE_1_NAME] → I. In-Memory Design
  - [PRINCIPLE_2_NAME] → II. CLI Interface
  - [PRINCIPLE_3_NAME] → III. Test-First (NON-NEGOTIABLE)
  - [PRINCIPLE_4_NAME] → IV. Clean Code Architecture
  - [PRINCIPLE_5_NAME] → V. Cross-Platform Compatibility
  - [PRINCIPLE_6_NAME] → VI. Minimal Viable Features
- Added sections: Additional Constraints, Development Workflow, Governance
- Removed sections: None
- Templates requiring updates:
  - .specify/templates/plan-template.md ⚠ pending (Constitution Check section needs alignment)
- Follow-up TODOs: None
-->
# Todo-CLI Constitution

## Core Principles

### I. In-Memory Design
Application must be in-memory only with no database required; Data persists only during runtime; Simple architecture with minimal external dependencies.

### II. CLI Interface
Every functionality accessible via command-line interface; Text-based input/output protocol: commands → stdout/stderr; Support both human-readable and structured formats.

### III. Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written before implementation → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced.

### IV. Clean Code Architecture
Follow clean code principles with proper Python project structure; Separation of concerns between CLI interface, business logic, and data models; Proper error handling and validation.

### V. Cross-Platform Compatibility
Support Windows (WSL 2) and Linux environments; Python 3.13+ compatibility required; Clear installation and usage documentation.

### VI. Minimal Viable Features
Implement only 5 core features: Add, Delete, Update, View, Mark Complete; No feature bloat - focus on core functionality; YAGNI principles applied strictly.

## Additional Constraints

Technology stack requirements: Python 3.13+, standard library only (no external dependencies)
Performance standards: Fast response times for basic operations, minimal memory usage
Documentation requirements: Clear README.md and CLAUDE.md with usage examples

## Development Workflow

Code review requirements: All changes must pass tests and follow clean code principles
Testing gates: Unit tests for all functions, integration tests for CLI interface
Quality standards: Follow PEP 8 style guidelines, proper type hints, comprehensive error handling

## Governance

Constitution supersedes all other practices; Amendments require documentation and approval; All PRs/reviews must verify compliance with these principles; Complexity must be justified with clear benefits.

**Version**: 1.0.0 | **Ratified**: 2025-12-25 | **Last Amended**: 2025-12-25