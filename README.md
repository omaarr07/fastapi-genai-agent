# fastapi-genai-agent

A small FastAPI backend I built to practice routing, Pydantic validation, JSON file storage, and sending order confirmation emails with `fastapi-mail`.

## What's Inside

- **FastAPI app & routes** (`main.py`, `src/routes/productRoute.py`, `src/routes/userRoute.py`)
  - Product CRUD and ordering (`POST /product/order`)
  - User lookup (`GET /user`)
- **DTOs & validation** (`src/dtos/productSchema.py`)
  - Pydantic models to validate incoming request bodies and structure responses (like `UserResponse`) before they hit route logic
- **Helpers & email flow** (`src/utils/utils.py`, `src/data/`)
  - JSON read/write helpers for local product and user data
  - Order confirmation emails using `fastapi-mail` (`ConnectionConfig`, `MessageSchema`, `FastMail`)

## Running Locally

1. Clone the repo and jump into the folder:
   ```bash
   git clone [https://github.com/omaarr07/fastapi-genai-agent.git](https://github.com/omaarr07/fastapi-genai-agent.git)
   cd fastapi-genai-agent
