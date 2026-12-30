
# Design

## 1. Flow

1. The browser sends the question to our Flask server.
2. The server checks that the question is not empty and not too long.
3. The server finds the best FAQ section using word matching.
4. If no section is found, reply:
   "I do not know. Please contact the office."
5. If a section is found, ask the AI to answer using only that section.
6. If AI is unavailable, show the FAQ section text instead.

## 2. RAG

RAG means Retrieval-Augmented Generation.

- Retrieval: Find the correct FAQ information first.
- Generation: AI generates an answer using that information.

We use simple word matching instead of vector search because it is easy to understand and suitable for a small FAQ project.

## 3. Files

| File | One job |
|---|---|
| app.py | Web routes: page, API, health |
| service.py | Decides what to reply |
| faq.py | Reads FAQ and finds a section |
| ai.py | Calls the AI model |
| limiter.py | Limits AI calls per minute |
| data/faq.md | Approved FAQ text |
| templates/index.html | The web page |
| static/style.css | Colours and layout |
| tests/ | Automatic tests |

## 4. Routes

| Route | Method | Purpose |
|---|---|---|
| / | GET, POST | Web page |
| /api/ask | POST | Returns JSON answer |
| /health | GET | Returns health status |

## 5. Decisions

- Flask: Simple and easy to explain.
- Word matching: Suitable for a small FAQ.
- API key: Stored in a server environment variable.
- Database: Not required.
- Student data: Not stored.

## 6. Build Route

Build route: Python and Flask.

Approved by: Mrs.M.ShanmugaPriya

Date: 30-12-2026
