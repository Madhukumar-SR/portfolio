# TaskFlow — Task management API

Flask CRUD API and browser interface. TASK_API_KEY enables writes; read-only by default. SQLite default; set TASK_DB to a persistent volume for durable storage. MySQL not implemented.

## Run locally
```sh
pip install -r requirements.txt
flask --app app run
```
## Railway
Service root `/task-management-api`, Dockerfile, health `/health`. Configure secrets privately. Deployment not yet verified.

## Public demo links

- [Render](https://madhu-taskflow.onrender.com)
- [Railway](https://taskflow-production-719efe36.up.railway.app)

These are the configured public URLs. Latest build and full browser verification are separate checks.
