# Data Models: Physical AI & Humanoid Robotics Book

## Chapter Entity

**Description**: Represents a book chapter with structured content

**Fields**:
- `id`: String (unique identifier for the chapter)
- `title`: String (chapter title)
- `slug`: String (URL-friendly identifier)
- `content`: String (markdown content of the chapter)
- `learningObjectives`: Array<String> (list of learning objectives)
- `introduction`: String (introduction section)
- `keyConcepts`: Array<String> (key concepts covered)
- `practicalExample`: String (practical example section)
- `summary`: String (chapter summary)
- `furtherReading`: Array<String> (further reading resources)
- `createdAt`: DateTime (creation timestamp)
- `updatedAt`: DateTime (last update timestamp)

**Validation Rules**:
- All required fields must be present
- Content must follow the mandatory chapter structure
- Title and slug must be unique across all chapters

## User Entity

**Description**: Represents a user of the book system (for optional features)

**Fields**:
- `id`: String (unique identifier)
- `email`: String (user email, required)
- `name`: String (user name)
- `preferences`: Object (user preferences including language settings)
- `createdAt`: DateTime (account creation timestamp)
- `updatedAt`: DateTime (last update timestamp)

**Validation Rules**:
- Email must be valid and unique
- Name is optional but if provided must be 2-50 characters

## ChatQuery Entity

**Description**: Represents a query made to the RAG chatbot

**Fields**:
- `id`: String (unique identifier)
- `userId`: String (reference to user, optional)
- `query`: String (the user's question)
- `response`: String (the chatbot's response)
- `sourceCitations`: Array<Object> (citations to book content)
- `createdAt`: DateTime (query timestamp)

**Validation Rules**:
- Query must not be empty
- Response must include source citations from book content

## TranslationCache Entity

**Description**: Caches translated content to improve performance

**Fields**:
- `id`: String (unique identifier)
- `originalContentId`: String (reference to original content)
- `targetLanguage`: String (language code, e.g., 'ur' for Urdu)
- `translatedContent`: String (the translated text)
- `createdAt`: DateTime (cache creation timestamp)
- `expiresAt`: DateTime (cache expiration timestamp)

**Validation Rules**:
- Original content ID and target language must form a unique combination
- Expiration time must be set to prevent stale cache

## State Transitions

### Chapter State Transitions
- `draft` → `review` → `published` (content workflow)

### User Preference State Transitions
- `default` → `customized` (when user sets preferences like language)

## Relationships

- `User` 1:M `ChatQuery` (a user can make multiple queries)
- `Chapter` 1:M `ChatQuery` (queries are based on chapter content through RAG)
- `Chapter` 1:M `TranslationCache` (a chapter can have multiple translations cached)