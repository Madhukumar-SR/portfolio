# QueryPilot — Text-to-SQL

Read-only SQLite with 240 synthetic records, SQL authorizer and bounded query execution. LLM-generated SQL optional; MySQL not implemented.

## Run locally
```sh
pip install -r requirements.txt
flask --app app run
```

## Deploy to Railway
Create a separate service with this folder as the root directory. The Dockerfile uses the assigned PORT. Configure variables from `.env.example` in Railway service settings (not in Git). Generate a public domain. Verify health or UI before listing as live. Review plan costs. Do not enter real personal information in public demos.

## Custom frontend
Static HTML, CSS and JavaScript served by Flask; JSON/multipart API endpoints. Health at `/health` and compatibility alias `/_stcore/health`. Optional LLM calls require server-side LLM_API_KEY, LLM_MODEL and LLM_ACCESS_TOKEN; use the private token in the UI. Never commit credentials. Core functionality remains available without LLM.

## Public demo links

- [Render](https://madhu-querypilot.onrender.com)
- [Railway](https://querypilot-production-f23ded4a.up.railway.app)

These are the configured public URLs. Latest build and full browser verification are separate checks.
