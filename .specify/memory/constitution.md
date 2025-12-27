<!--
Sync Impact Report:
Version change: Initial creation -> v1.0.0
List of modified principles:
  - Simplicity Over Complexity
  - Content Accuracy and Minimalism (NON-NEGOTIABLE)
  - Free-Tier Architecture
  - RAG Chatbot Fidelity
  - Consistent Style and Formatting
  - Fast Build and Clean Structure
  - Production-Safe Code
Added sections:
  - Content Standards
  - Technical Architecture
  - Governance
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md ⚠ pending
  - .specify/templates/spec-template.md ⚠ pending
  - .specify/templates/tasks-template.md ⚠ pending
  - .specify/templates/commands/*.md ⚠ pending
Follow-up TODOs: None
-->
# Project Constitution: Physical AI & Humanoid Robotics — Book

## Version: v1.0.0
## Ratification Date: 2025-12-23
## Last Amended Date: 2025-12-23

## 1. Purpose & Vision

The purpose of this project is to create a short, clean, professional AI-Native textbook based on the Physical AI & Humanoid Robotics course. The book must serve as a fast, simple, high-quality, beautiful, learning resource that works perfectly with a built-in RAG chatbot and modern Docusaurus UI.

## 2. Core Deliverables

The book will contain 6 short, focused chapters: Introduction to Physical AI, Basics of Humanoid Robotics, ROS 2 Fundamentals, Digital Twin Simulation (Gazebo + Isaac), Vision-Language-Action Systems, and Capstone: Simple AI-Robot Pipeline. Content must stay concise, accurate, and easy to understand. UI must be clean, modern, minimal, and fast.

## 3. Core Principles

### 3.1. Simplicity Over Complexity
**Rule:** All architectural and implementation choices MUST prioritize simplicity, minimizing external dependencies, aiming for a flat project structure, and utilizing straightforward language in both code and content.
**Rationale:** To ensure maintainability, rapid development, and ease of understanding for readers and contributors, aligning with the "fast, simple, high-quality" purpose.

### 3.2. Content Accuracy and Minimalism (NON-NEGOTIABLE)
**Rule:** All book content MUST be technically correct, verified, concise, and minimal, with runnable examples where applicable.
**Rationale:** To provide a high-quality learning resource that is trustworthy and efficient, directly supporting the "accurate and easy to understand" goal.

### 3.3. Free-Tier Architecture
**Rule:** The project architecture MUST be designed to operate within the free-tier limits of services such as Neon and Qdrant, prioritizing CPU-friendly workflows and lightweight embeddings.
**Rationale:** To ensure the project remains accessible and cost-effective for deployment and experimentation, fulfilling the "Free-tier-compatible architecture for embeddings and API usage" constraint.

### 3.4. RAG Chatbot Fidelity
**Rule:** The RAG chatbot MUST answer ONLY from the book's text, providing source citations for all responses, and MUST NOT hallucinate or introduce external information.
**Rationale:** To ensure the chatbot is a reliable learning tool that reinforces book content, adhering to the "RAG chatbot answers ONLY from book text" principle.

### 3.5. Consistent Style and Formatting
**Rule:** All content MUST maintain a consistent writing style and formatting, utilizing Docusaurus Markdown conventions, and adhering to a standardized chapter structure. The UI MUST be clean, modern, minimal, and fast.
**Rationale:** To ensure a professional, cohesive, and enjoyable user experience, consistent with the "beautiful, learning resource" and "clean, modern, minimal, and fast UI" goals.

### 3.6. Fast Build and Clean Structure
**Rule:** The project build process MUST complete in under 30 seconds, with minimal assets, and a clean, statically generated output.
**Rationale:** To support rapid iteration during development and efficient deployment to platforms like GitHub Pages, ensuring a "Fast build, clean structure, and production-safe code."

### 3.7. Production-Safe Code
**Rule:** All code MUST adhere to production safety standards, including no hardcoded secrets, robust input validation, pinned dependencies, and explicit error handling.
**Rationale:** To ensure the reliability, security, and stability of the deployed application, aligning with the "production-safe code" principle.

## 4. Content Standards

### 4.1. Mandatory Chapter Structure
Each chapter MUST adhere to the following structure:
- Learning Objectives
- Introduction
- Key Concepts
- Practical Example
- Summary
- Further Reading

### 4.2. Chapter Validation Checklist
Before publishing, each chapter MUST pass the following checks:
- [ ] Content is concise and accurate.
- [ ] All technical information is verified.
- [ ] Examples (if any) are runnable and correct.
- [ ] Follows Docusaurus Markdown conventions.
- [ ] Adheres to the mandatory chapter structure.

## 5. Technical Architecture

### 5.1. Stack Constraints
- **Frontend:** Docusaurus 3.x
- **Backend:** FastAPI
- **Database/Vector Store:** Qdrant (for RAG)
- **Database:** Neon (for general data, if needed)

### 5.2. Performance Budgets
- **Page Load Time:** < 2 seconds
- **Chatbot Response Time:** < 5 seconds

### 5.3. Data Flow Diagram
*(TODO: Include a complete data flow diagram for the RAG chatbot and other data interactions.)*

## 6. Governance

### 6.1. Amendment Process
Amendments to this constitution MUST be proposed via a Pull Request, discussed, and approved by the core project maintainers. Significant changes (MAJOR version bumps) require a two-thirds majority approval.

### 6.2. Versioning Policy
This constitution will follow Semantic Versioning (MAJOR.MINOR.PATCH):
- **MAJOR:** Backward incompatible governance/principle removals or redefinitions.
- **MINOR:** New principle/section added or materially expanded guidance.
- **PATCH:** Clarifications, wording, typo fixes, non-semantic refinements.

### 6.3. Compliance Verification
Compliance with these principles will be reviewed quarterly during project retrospectives. A formal compliance checklist MUST be completed for each major release.

### 6.4. Violation Handling
Any identified violations of these principles MUST be documented, prioritized, and addressed with corrective actions in subsequent development sprints.

## 7. Key Features

- **Docusaurus-based textbook** with clean layout.
- **Integrated RAG chatbot** (Qdrant + Neon + FastAPI).
- **"Select text → Ask AI"** interaction.
- **Ready structure for:** Personalize Chapter button, Urdu Translation button, User profile–based content (optional).
- **User authentication (signup/login)** using better-Auth.
- **One-click Urdu translation** for every chapter.
- **Auto-generated summaries, quizzes and learning boosters.**

## 8. Constraints

- Minimal compute usage.
- Lightweight embeddings (for free tiers).
- Keep chapter size small and clean.

## 9. Success Criteria

- Book builds successfully with no issues.
- RAG chatbot returns accurate answers from book content.
- UI looks clean, modern, and professional.
- Chapters are short, well-formatted, and aligned with course outcomes.
- Project deploys smoothly to GitHub Pages.
