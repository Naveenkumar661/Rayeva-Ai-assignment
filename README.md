# Rayeva AI Systems - Internship Assignment

### Modules Implemented
1. **Module 1: Auto-Category & Tag Generator**
   - Automatically processes product names into structured JSON.
   - Includes categories, sub-categories, and SEO tags.
2. **Module 4: Logic-Grounded Support Bot**
   - Provides order status updates.
   - **Sentiment Analysis:** Detects angry users and triggers an `[ESCALATE]` tag for human intervention.

### Technical Implementation
- **Architecture:** Built using a **Service Layer Pattern**. This allows the system to run in "Development Mode" (Mock API) or "Production Mode" (Live Gemini/OpenAI API) by switching a single function.
- **Persistence:** All AI inputs and outputs are recorded in `ai_logs.txt` for auditing.
- **Security:** Uses `.env` files for API key management (ready for production).

### How to Run
1. Ensure Python 3.13 is installed.
2. Run `python main.py` in the terminal.
3. Check `ai_logs.txt` to see the generated data.