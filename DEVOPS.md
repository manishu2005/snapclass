

\# SnapClass - DevOps Guide



\## 1. Overview



SnapClass uses Docker for local containerization and GitHub Actions for Continuous Integration (CI).



The existing Streamlit Cloud deployment remains unchanged.



\## 2. Technology Stack



\- Python 3.11

\- Streamlit

\- Docker

\- Docker Compose

\- GitHub Actions

\- Supabase



\## 3. Prerequisites



Install the following:



\- Git

\- Docker Desktop

\- Docker Compose

\- GitHub account



Ensure Docker Desktop is running before executing Docker commands.



\## 4. Project Configuration



Create the local Streamlit secrets file:



```powershell

Copy-Item .streamlit/secrets.toml.example .streamlit/secrets.toml

```



Configure these values in `.streamlit/secrets.toml`:



\- SUPABASE\_URL

\- SUPABASE\_KEY

\- SUPABASE\_SERVICE\_ROLE\_KEY



Never commit `secrets.toml` or expose credentials publicly.



\## 5. Run SnapClass Using Docker



Build and start the application:



```powershell

docker compose up -d --build

```



Check running containers:



```powershell

docker compose ps

```



View application logs:



```powershell

docker compose logs -f snapclass

```



Open the application:



http://localhost:8501



Stop the application:



```powershell

docker compose down

```



\## 6. Docker Architecture



\- Dockerfile defines the Python 3.11 runtime and system dependencies.

\- docker-compose.yml manages the application container.

\- Port 8501 exposes the Streamlit application.

\- `snapclass\_models` is a named Docker volume for persistent model files.

\- `.streamlit` is mounted read-only for local configuration.



\## 7. GitHub Actions CI



Workflow location:



`.github/workflows/ci.yml`



The workflow runs on:



\- Push to `main`

\- Push to `devops`

\- Pull requests targeting `main`

\- Manual workflow dispatch



\### CI Jobs



\*\*Job 1: Python Syntax Validation\*\*



Uses Python 3.11 and compileall to check Python syntax.



\*\*Job 2: Docker Image Build\*\*



Builds the SnapClass Docker image.



The Docker build runs only after Python validation succeeds.



\## 8. Security



\- `.gitignore` excludes local secrets.

\- `.dockerignore` excludes secrets from the Docker build context.

\- Supabase credentials must remain local.

\- Use GitHub Actions secrets if future workflows require credentials.

\- Never hardcode API keys in source code.



\## 9. Development Workflow



1\. Create a feature branch.

2\. Make code changes.

3\. Run local validation.

4\. Build and test the Docker image.

5\. Push the branch to GitHub.

6\. Open a Pull Request.

7\. Verify GitHub Actions checks.

8\. Merge after successful review.



\## 10. Useful Commands



| Task | Command |

|---|---|

| Build | `docker compose build` |

| Start | `docker compose up -d` |

| Stop | `docker compose down` |

| Logs | `docker compose logs -f` |

| Status | `docker compose ps` |

| Python validation | `docker compose exec snapclass python -m compileall -q .` |

| Compose validation | `docker compose config --quiet` |



