# creating-AI-research-agent.
# AI Research Agent

A single CrewAI agent that searches DuckDuckGo and writes a report, using Groq (`openai/gpt-oss-120b`) and Streamlit.

## Deploy
1. Get a free API key at https://console.groq.com/keys
2. Upload these files to a GitHub repository.
3. On https://share.streamlit.io click **Create app** and pick the repo. Main file: `app.py`.
4. Under **Advanced settings** choose Python 3.12 and add this secret:

       GROQ_API_KEY = "your_key_here"

5. Click **Deploy**.
