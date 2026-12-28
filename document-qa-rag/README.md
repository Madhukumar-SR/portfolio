# DocLens — PDF document Q&A

TF-IDF vectors indexed by FAISS (sparse fallback). Optional LLM-generated answer with page evidence. PDF text only; no OCR.

## Run locally
```sh
pip install -r requirements.txt
streamlit run app.py
```

## Deploy to Railway
Create a separate service with this folder as the root directory. The Dockerfile uses the assigned PORT. Configure variables from `.env.example` in Railway service settings (not in Git). Generate a public domain. Verify health or UI before listing as live. Review plan costs. Do not enter real personal information in public demos.
