# Madhu — Five portfolio applications

Independent source folders on the railway-projects branch. The main portfolio branch is unchanged.

| Application | Source folder | Stack |
|---|---|---|
| DocLens | [document-qa-rag](document-qa-rag/) | Streamlit, Python, FAISS |
| QueryPilot | [text-to-sql](text-to-sql/) | Streamlit, SQLite |
| PromptLab | [prompt-eval-toolkit](prompt-eval-toolkit/) | Streamlit, optional LLM API |
| PeopleOps | [employee-management](employee-management/) | Spring Boot, H2/MySQL |
| TaskFlow | [task-management-api](task-management-api/) | Flask, SQLite |

Each service has a Dockerfile and environment variable template. Deploy on Railway with its folder as service root, then verify the public domain. No Vercel or Render configuration. Railway deployment status: successful for all five services; end-to-end feature checks remain pending. LLM generation requires server-side LLM_API_KEY and LLM_MODEL. Public writes disabled by default for PeopleOps and TaskFlow; use only fictional data. Durable storage requires persistent database/volume configuration. Railway builds succeeded; provider API and hosted UI remain unverified.


## Railway demo links

| Application | Source | Demo |
|---|---|---|
| DocLens AI | [Code](https://github.com/Madhukumar-SR/portfolio/tree/railway-projects/document-qa-rag) | [Open demo](https://doclens-production-6a6e1a01.up.railway.app) |
| QueryPilot | [Code](https://github.com/Madhukumar-SR/portfolio/tree/railway-projects/text-to-sql) | [Open demo](https://querypilot-production-f23ded4a.up.railway.app) |
| PromptLab | [Code](https://github.com/Madhukumar-SR/portfolio/tree/railway-projects/prompt-eval-toolkit) | [Open demo](https://promptlab-production-bb2b2f34.up.railway.app) |
| PeopleOps | [Code](https://github.com/Madhukumar-SR/portfolio/tree/railway-projects/employee-management) | [Open demo](https://peopleops-production-cc85ec3a.up.railway.app) |
| TaskFlow | [Code](https://github.com/Madhukumar-SR/portfolio/tree/railway-projects/task-management-api) | [Open demo](https://taskflow-production-719efe36.up.railway.app) |

Railway reports successful deployments. LLM generation requires configured credentials, and public write operations are disabled by default. Full browser testing is pending.
