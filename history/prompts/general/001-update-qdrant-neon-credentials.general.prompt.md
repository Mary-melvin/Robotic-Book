---
id: "001"
title: "Update Qdrant and Neon Database Credentials"
stage: "general"
date_iso: "2025-12-23"
surface: "agent"
model: "Claude Sonnet 4.5"
feature: "none"
branch: "001-book-generation"
user: "USER"
command: "update credentials"
labels: ["qdrant", "neon", "database", "configuration"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - "/mnt/c/Users/USER/Desktop/Robotic Book/backend/.env"
  - "/mnt/c/Users/USER/Desktop/Robotic Book/specs/001-book-generation/quickstart.md"
  - "/mnt/c/Users/USER/Desktop/Robotic Book/backend/app/utils/vector_store.py"
tests_yaml: []
---

## Prompt
Update the Qdrant and Neon database credentials in the project with the new values:
- QDRANT_URL: https://fe178475-19b7-4999-b0c4-9700731990c2.europe-west3-0.gcp.cloud.qdrant.io
- QDRANT_API_KEY: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.ed3DvqYNXo99w8V2aAz22zIlklHq2-ocuC-ECAw2Llk
- NEON_DATABASE_URL: postgresql://neondb_owner:npg_Bx1WhFmNUO8X@ep-square-night-adpdtuu7-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require

## Response
Updated the credentials in:
1. backend/.env file - Updated both Qdrant and Neon database URLs
2. specs/001-book-generation/quickstart.md - Updated example in the quickstart guide
3. backend/app/utils/vector_store.py - Added comment to clarify cloud instance handling

Verified the Qdrant connection works with the new credentials by testing the connection successfully. The connection returned the existing collection "book_chunks", confirming the credentials are valid.