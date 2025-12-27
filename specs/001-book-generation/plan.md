# Implementation Plan: Physical AI & Humanoid Robotics Book

**Branch**: `001-book-generation` | **Date**: 2025-12-23 | **Spec**: [specs/001-book-generation/spec.md](specs/001-book-generation/spec.md)
**Input**: Feature specification from `/specs/001-book-generation/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Development of a Physical AI & Humanoid Robotics textbook using Docusaurus 3.x framework with integrated RAG chatbot powered by FastAPI, Qdrant, and Neon. The system will provide a clean, modern UI with 6 structured chapters, "select text → ask AI" interaction, Urdu translation capability, and auto-generated learning materials. The architecture prioritizes simplicity, free-tier compatibility, and fast build times under 30 seconds.

## Technical Context

**Language/Version**: JavaScript/TypeScript (Node.js LTS), Python 3.11 (for backend services)
**Primary Dependencies**: Docusaurus 3.x, FastAPI, Qdrant, Neon, better-auth
**Storage**: Docusaurus static files, Qdrant vector store, Neon database
**Testing**: Jest (frontend), pytest (backend)
**Target Platform**: Web-based (GitHub Pages), with FastAPI backend service
**Project Type**: Web application (frontend + backend)
**Performance Goals**: <2s page load time, <5s chatbot response time, <30s build time
**Constraints**: Free-tier compatible, lightweight embeddings, minimal compute usage
**Scale/Scope**: Educational textbook with 6 chapters, RAG chatbot, translation features

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Simplicity Over Complexity**: Architecture prioritizes minimal dependencies and flat structure. ✅
**Content Accuracy and Minimalism**: All book content must be technically correct and concise. ✅
**Free-Tier Architecture**: System operates within Neon and Qdrant free-tier limits. ✅
**RAG Chatbot Fidelity**: Chatbot answers ONLY from book text with source citations. ✅
**Consistent Style and Formatting**: Uses Docusaurus Markdown conventions and standardized chapter structure. ✅
**Fast Build and Clean Structure**: Build process completes in under 30 seconds. ✅
**Production-Safe Code**: All code includes input validation, pinned dependencies, and explicit error handling. ✅

## Project Structure

### Documentation (this feature)

```text
specs/001-book-generation/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
my-website/
├── docs/                # Book content in Docusaurus format
│   ├── intro-to-physical-ai/
│   ├── basics-humanoid-robotics/
│   ├── ros2-fundamentals/
│   ├── digital-twin-simulation/
│   ├── vision-language-action/
│   └── capstone-ai-robot/
├── src/
│   ├── components/      # Docusaurus React components
│   ├── pages/           # Custom pages
│   └── css/             # Custom styles
├── static/              # Static assets
├── docusaurus.config.js # Docusaurus configuration
├── package.json         # Dependencies and scripts
└── sidebars.js          # Navigation structure

backend/
├── app/
│   ├── main.py          # FastAPI application
│   ├── models/          # Data models
│   ├── services/        # Business logic
│   ├── api/             # API endpoints
│   └── utils/           # Utility functions
├── requirements.txt     # Python dependencies
└── pyproject.toml       # Project configuration

tests/
├── contract/
├── integration/
└── unit/
```

**Structure Decision**: Web application structure with Docusaurus frontend and FastAPI backend, following the constitution's stack constraints of Docusaurus 3.x, FastAPI, Qdrant, and Neon.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
