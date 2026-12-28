# TaskFlow — Task management API

Flask CRUD API and browser interface. TASK_API_KEY enables writes; read-only by default. SQLite default; set TASK_DB to a persistent volume for durable storage. MySQL not implemented.

## Run locally
```sh
pip install -r requirements.txt
flask --app app run
```
## Railway
Service root `/task-management-api`, Dockerfile, health `/health`. Configure secrets privately. Deployment not yet verified.
