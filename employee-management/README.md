# PeopleOps — Employee management

Spring Boot REST and browser dashboard. In-memory H2 by default; configure JDBC_URL, DB_USER and DB_PASSWORD for MySQL. EMPLOYEE_API_KEY enables writes; only synthetic data in public demo. Java build not verified locally.

## Run locally
Java 21 and Maven required.
```sh
mvn spring-boot:run
```
## Railway
Set service root to `/employee-management`, use Dockerfile, health `/health`, and configure environment variables privately. Do not commit secrets. Deployment not yet verified.

## Public demo links

- [Render](https://madhu-peopleops.onrender.com)
- [Railway](https://peopleops-production-cc85ec3a.up.railway.app)

These are the configured public URLs. Latest build and full browser verification are separate checks.
