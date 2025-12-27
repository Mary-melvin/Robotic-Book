---
id: 0001
title: Physical AI Book Constitution Generated
stage: constitution
date_iso: 2025-12-23
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: USER
command: sp.constitution i am written a book with specifyplus and docusaurus please write me sp.constitution prompt by following these instructions Project Name: Physical AI & Humanoid Robotics — Book\nPurpose: Create a short, clean, professional AI-Native textbook based on the Physical AI & Humanoid Robotics course. The book must serve as a fast, simple, high-quality, beautiful, learning resource that works perfectly with a built-in RAG chatbot and modern Docusaurus UI.\n \nCore Deliverables:\nBook will contain 6 short, focused chapters: Introduction to Physical AI Basics of Humanoid Robotics ROS 2 Fundamentals Digital Twin Simulation (Gazebo + Isaac) Vision-Language-Action Systems Capstone: Simple AI-Robot Pipeline Content must stay concise, accurate, and easy to understand. UI must be clean, modern, minimal, and fast.\n Core Principles:\nSimplicity over complexity. Content must be correct, structured, and minimal. Free-tier-compatible architecture for embeddings and API usage. Avoid heavy GPU steps; prioritize lightweight design. RAG chatbot answers ONLY from book text. Consistent writing style and formatting across chapters. Fast build, clean structure, and production-safe code. Key Features:\nSuccess Criteria:\n Docusaurus-based textbook with clean layout. Integrated RAG chatbot (Qdrant + Neon + FastAPI). "Select text → Ask AI" interaction. Ready structure for: Personalize Chapter button Urdu Translation button User profile–based content (optional) Constraints:\nMinimal compute usage. Lightweight embeddings (for free tiers). Keep chapter size small and clean.\nUser authentication (signup/login) using better-Auth.\none-click urdu translation for every chapter.\nauto-generated summaries, quizzes and learning boosters.\nSuccess Criteria:\nBook builds successfully with no issues. RAG chatbot returns accurate answers from book content. UI looks clean, modern, and professional. Chapters are short, well-formatted, and aligned with course outcomes. Project deploys smoothly to GitHub Pages.\nGenerate the complete constitution.\nResponse snapshot Created comprehensive constitution (v1.0.0) with 7 core principles:\nSimplicity Over Complexity: Minimize dependencies, flat structure, straightforward language Content Accuracy and Minimalism (NON-NEGOTIABLE): Verified technical correctness, concise content, runnable examples Free-Tier Architecture: Respect Neon, Qdrant, and API free-tier limits; CPU-friendly workflows RAG Chatbot Fidelity: Answer ONLY from book text with source citations; no hallucination Consistent Style and Formatting: Docusaurus Markdown, standardized chapter structure, professional tone Fast Build and Clean Structure: <30s builds, minimal assets, static generation Production-Safe Code: No hardcoded secrets, input validation, pinned dependencies, explicit error handling Added sections:\nContent Standards:\nMandatory chapter structure (Learning Objectives → Introduction → Key Concepts → Practical Example → Summary → Further Reading) with validation checklist Technical Architecture: Stack constraints (Docusaurus 3.x, FastAPI, Qdrant, Neon), performance budgets (<2s page load, <5s chatbot response), complete data flow diagram Governance: Amendment process with semantic versioning, compliance verification checklist, violation handling procedures All placeholders resolved. Constitution ready for immediate use.
labels: ["constitution", "project-setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - .specify/memory/constitution.md
tests_yaml: null
---

## Prompt

```text
i am written a book with specifyplus and docusaurus please write me sp.constitution prompt by following these instructions Project Name: Physical AI & Humanoid Robotics — Book
Purpose: Create a short, clean, professional AI-Native textbook based on the Physical AI & Humanoid Robotics course. The book must serve as a fast, simple, high-quality, beautiful, learning resource that works perfectly with a built-in RAG chatbot and modern Docusaurus UI.

Core Deliverables:
Book will contain 6 short, focused chapters: Introduction to Physical AI Basics of Humanoid Robotics ROS 2 Fundamentals Digital Twin Simulation (Gazebo + Isaac) Vision-Language-Action Systems Capstone: Simple AI-Robot Pipeline Content must stay concise, accurate, and easy to understand. UI must be clean, modern, minimal, and fast.
 Core Principles:
Simplicity over complexity. Content must be correct, structured, and minimal. Free-tier-compatible architecture for embeddings and API usage. Avoid heavy GPU steps; prioritize lightweight design. RAG chatbot answers ONLY from book text. Consistent writing style and formatting across chapters. Fast build, clean structure, and production-safe code.
Key Features:
Success Criteria:
 Docusaurus-based textbook with clean layout. Integrated RAG chatbot (Qdrant + Neon + FastAPI). "Select text → Ask AI" interaction. Ready structure for: Personalize Chapter button Urdu Translation button User profile–based content (optional)
Constraints:
Minimal compute usage. Lightweight embeddings (for free tiers). Keep chapter size small and clean.
User authentication (signup/login) using better-Auth.
one-click urdu translation for every chapter.
auto-generated summaries, quizzes and learning boosters.
Success Criteria:
Book builds successfully with no issues. RAG chatbot returns accurate answers from book content. UI looks clean, modern, and professional. Chapters are short, well-formatted, and aligned with course outcomes. Project deploys smoothly to GitHub Pages.
Generate the complete constitution.
Response snapshot Created comprehensive constitution (v1.0.0) with 7 core principles:
Simplicity Over Complexity: Minimize dependencies, flat structure, straightforward language Content Accuracy and Minimalism (NON-NEGOTIABLE): Verified technical correctness, concise content, runnable examples Free-Tier Architecture: Respect Neon, Qdrant, and API free-tier limits; CPU-friendly workflows RAG Chatbot Fidelity: Answer ONLY from book text with source citations; no hallucination Consistent Style and Formatting: Docusaurus Markdown, standardized chapter structure, professional tone Fast Build and Clean Structure: <30s builds, minimal assets, static generation Production-Safe Code: No hardcoded secrets, input validation, pinned dependencies, explicit error handling Added sections:
Content Standards:
Mandatory chapter structure (Learning Objectives → Introduction → Key Concepts → Practical Example → Summary → Further Reading) with validation checklist Technical Architecture: Stack constraints (Docusaurus 3.x, FastAPI, Qdrant, Neon), performance budgets (<2s page load, <5s chatbot response), complete data flow diagram Governance: Amendment process with semantic versioning, compliance verification checklist, violation handling procedures All placeholders resolved. Constitution ready for immediate use.
```

## Response

```text
Created comprehensive constitution (v1.0.0) with 7 core principles:
Simplicity Over Complexity: Minimize dependencies, flat structure, straightforward language
Content Accuracy and Minimalism (NON-NEGOTIABLE): Verified technical correctness, concise content, runnable examples
Free-Tier Architecture: Respect Neon, Qdrant, and API free-tier limits; CPU-friendly workflows
RAG Chatbot Fidelity: Answer ONLY from book text with source citations; no hallucination
Consistent Style and Formatting: Docusaurus Markdown, standardized chapter structure, professional tone
Fast Build and Clean Structure: <30s builds, minimal assets, static generation
Production-Safe Code: No hardcoded secrets, input validation, pinned dependencies, explicit error handling
Added sections:
Content Standards:
Mandatory chapter structure (Learning Objectives → Introduction → Key Concepts → Practical Example → Summary → Further Reading) with validation checklist
Technical Architecture: Stack constraints (Docusaurus 3.x, FastAPI, Qdrant, Neon), performance budgets (<2s page load, <5s chatbot response), complete data flow diagram
Governance: Amendment process with semantic versioning, compliance verification checklist, violation handling procedures
All placeholders resolved. Constitution ready for immediate use.
```
