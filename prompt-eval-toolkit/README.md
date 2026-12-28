# PromptLab — Prompt library and evaluation

Session-local prompt versions, actual API comparison with exact/contains/JSON checks and manual scoring. LLM configuration required for automatic comparison.

## Run locally
```sh
pip install -r requirements.txt
streamlit run app.py
```

## Deploy to Railway
Create a separate service with this folder as the root directory. The Dockerfile uses the assigned PORT. Configure variables from `.env.example` in Railway service settings (not in Git). Generate a public domain. Verify health or UI before listing as live. Review plan costs. Do not enter real personal information in public demos.
