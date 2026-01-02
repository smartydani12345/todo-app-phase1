# Phase I Todo App Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All development MUST follow the Spec → Plan → Tasks → Implement workflow without exception. No implementation begins without approved specification and architectural plan. Each phase must be explicitly approved before proceeding to the next. All work must be traceable through Prompt History Records (PHRs).

### II. Clean Code and Python Best Practices
Code MUST adhere to PEP 8 style guidelines with type hints for all function signatures. All functions and classes require docstrings. Functions should remain under 20 lines where possible. Use meaningful variable and function names. Follow separation of concerns principle with modular code structure.

### III. Test-First Development
While full TDD is aspirational for this phase, all implemented features MUST be manually tested against acceptance criteria. Testing checklist in specification must be completed. All edge cases and error conditions must be validated. No feature is considered complete without successful test validation.

### IV. In-Memory Storage Constraint
Data MUST be stored in-memory using Python data structures only (list, dict, or custom classes). NO persistent storage allowed (no files, databases, or external storage). Data lifetime is application runtime only. This constraint is absolute and cannot be violated.

### V. Command-Line Interface Excellence
Application MUST provide an interactive menu-driven CLI experience. All user interactions must be clear, concise, and well-formatted. Immediate feedback required for all actions. Error messages must be user-friendly and actionable. Menu must be intuitive and easy to navigate.

### VI. Complete Feature Implementation
All 5 core features MUST be fully implemented:
1. Add task (title + optional description)
2. View/list all tasks with status indicators
3. Update task details (title and/or description)
4. Delete task by ID with confirmation
5. Mark task as complete/incomplete (toggle status)

No partial implementations accepted. Each feature must handle all specified edge cases and error conditions.

## Technology Stack

### Required Dependencies
- **Python**: Version 3.13 or higher (MANDATORY)
- **Standard Library Only**: No external packages allowed
- **Development Tools**: UV for project management, Claude Code for implementation, Spec-Kit Plus for workflow

### Prohibited Dependencies
- External Python packages (pip packages)
- Database libraries (SQLite, PostgreSQL, etc.)
- File I/O persistence libraries
- Web frameworks or GUI libraries
- Any non-standard library imports

## Development Workflow

### Phase 1: Specification
Create `specs/[feature]-spec.md` with:
- Complete requirements and user stories
- Data models and validation rules
- Feature behaviors with inputs/outputs
- Error handling and edge cases
- Acceptance criteria and testing requirements

### Phase 2: Planning
Create `plans/[feature]-plan.md` with:
- Architectural decisions and rationale
- Module structure and responsibilities
- Data structure implementation choices
- API/interface contracts
- Non-functional requirements (performance, usability)

### Phase 3: Task Breakdown
Create `tasks/[feature]-tasks.md` with:
- Dependency-ordered implementation tasks
- Specific acceptance criteria per task
- Test cases for validation
- Clear, actionable task descriptions

### Phase 4: Implementation
Execute via Claude Code following:
- Implement tasks in dependency order
- No manual coding (Claude Code only)
- Validate each task against acceptance criteria
- Document all prompts in history/prompts/
- Create PHR for each significant interaction

## Repository Structure

```
.
├── .specify/
│   ├── memory/
│   │   └── constitution.md          # This file
│   ├── templates/                   # SDD templates
│   └── scripts/                     # Workflow automation
├── specs/
│   └── 001-requirements-spec.md     # Feature specifications
├── plans/
│   └── 001-architecture-plan.md     # Architecture plans
├── tasks/
│   └── 001-implementation-tasks.md  # Task breakdowns
├── src/
│   ├── main.py                      # Application entry point
│   └── [modules].py                 # Implementation modules
├── history/
│   ├── prompts/                     # Prompt History Records
│   │   ├── constitution/
│   │   ├── general/
│   │   └── [feature-name]/
│   └── adr/                         # Architecture Decision Records
├── CLAUDE.md                        # Claude Code instructions
└── README.md                        # Setup and usage guide
```

## Governance

### Constitution Authority
This constitution supersedes all other development practices and preferences. Any deviation requires explicit documentation and user approval. When in doubt, refer to this document for guidance.

### Amendment Process
1. Identify need for constitutional change
2. Document rationale and impact analysis
3. Propose amendment with specific changes
4. Obtain explicit user approval
5. Update version number (MAJOR for breaking changes)
6. Record amendment in version history

### Compliance Requirements
- All Claude Code interactions must reference constitutional principles
- Each deliverable must be validated against constitution
- Violations must be identified and corrected immediately
- Success criteria: 100% compliance with all constitutional principles

### Quality Gates
- Specification phase: All requirements documented, user approved
- Planning phase: Architecture decisions documented, approach validated
- Task phase: All tasks defined with acceptance criteria, dependency order verified
- Implementation phase: All features working, all tests passing, all checklist items complete

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02
