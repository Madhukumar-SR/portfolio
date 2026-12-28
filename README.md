# Madhu — Five portfolio applications

Independent source folders on the railway-projects branch. The main portfolio branch is unchanged.

| Application | Source folder | Stack |
|---|---|---|
| DocLens | [document-qa-rag](document-qa-rag/) | Streamlit, Python, FAISS |
| QueryPilot | [text-to-sql](text-to-sql/) | Streamlit, SQLite |
| PromptLab | [prompt-eval-toolkit](prompt-eval-toolkit/) | Streamlit, optional LLM API |
| PeopleOps | [employee-management](employee-management/) | Spring Boot, H2/MySQL |
| TaskFlow | [task-management-api](task-management-api/) | Flask, SQLite |

Each service has a Dockerfile and environment variable template. Deploy on Railway with its folder as service root, then verify the public domain. No Vercel or Render configuration. No live links yet. LLM generation requires server-side LLM_API_KEY and LLM_MODEL. Public writes disabled by default for PeopleOps and TaskFlow; use only fictional data. Durable storage requires persistent database/volume configuration. Java build, provider API and hosted UI remain unverified.
