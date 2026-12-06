# SnapClass

SnapClass is a Streamlit-based attendance application that uses AI-assisted face and voice recognition to help teachers manage classroom attendance. Teachers can create subjects, share class join links or QR codes, process classroom photos for face recognition, and review attendance records. Students can sign in using Face ID, register their profiles, enroll in subjects, and optionally add a voice profile for voice-based attendance.

The project also includes a Docker-based development environment, automated CI validation, container security scanning, and dependency update automation.

## Features

### Application Features

- Student and teacher portals built with Streamlit
- Teacher registration and login with hashed passwords
- Subject creation, management, and sharing through join links and QR codes
- Student Face ID login and profile registration
- Face-recognition attendance from uploaded classroom photos
- Optional voice enrollment and voice-based attendance
- Supabase-backed storage for teachers, students, subjects, enrollments, and attendance logs
- Attendance summaries for students and teacher-side attendance records

### DevOps Features

- Docker-based application containerization
- Docker Compose for local container orchestration
- Optimized Docker image with Python 3.11 slim base image
- Docker health checks for application availability
- Persistent Docker volume for pretrained models
- Read-only mounting of Streamlit configuration
- Container runtime hardening using dropped Linux capabilities and `no-new-privileges`
- Container process limit and log rotation
- GitHub Actions CI pipeline
- Automated Python tests and compilation validation
- Docker image build validation in CI
- Trivy vulnerability scanning for HIGH and CRITICAL vulnerabilities
- Dependabot automation for Python, Docker, and GitHub Actions dependencies

## Tech Stack

### Application

- Python
- Streamlit
- Supabase
- dlib and face recognition models
- scikit-learn
- SpeechBrain, TorchAudio, and Librosa
- Segno for QR code generation
- Pandas and NumPy

### DevOps and Automation

- Docker
- Docker Compose
- GitHub Actions
- Trivy
- Dependabot
- Git and GitHub

## Project Structure

```text
.
|-- app.py
|-- base_layout.py
|-- requirements.txt
|-- Dockerfile
|-- docker-compose.yml
|-- .dockerignore
|-- pytest.ini
|
|-- .github/
|   |-- workflows/
|   |   `-- ci.yml
|   `-- dependabot.yml
|
|-- tests/
|   `-- test_voice_pipeline.py
|
|-- pretrained_models/
|
|-- src/
|   |-- components/
|   |-- database/
|   |-- pipelines/
|   |   |-- face_pipeline.py
|   |   |-- voice_pipeline.py
|   |   `-- voice_utils.py
|   `-- screens/
|
`-- .streamlit/
    |-- config.toml
    `-- secrets.toml
```

## Getting Started

### 1. Clone the project

```bash
git clone https://github.com/manishu2005/snapclass.git
cd snapclass
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

The project uses `dlib-bin` and face recognition models. If installation fails, make sure your Python version is compatible with the available `dlib-bin` wheel.

### 4. Configure Streamlit secrets

Create or update `.streamlit/secrets.toml`:

```toml
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your-supabase-anon-key"
SUPABASE_SERVICE_ROLE_KEY = "your-supabase-service-role-key"
```

`SUPABASE_SERVICE_ROLE_KEY` is used for privileged subject creation. Keep it private. Never commit real production credentials.

### 5. Run the application

```bash
streamlit run app.py
```

The application opens at the local Streamlit URL shown in the terminal, normally:

```text
http://localhost:8501
```

## Docker Setup

SnapClass includes a Dockerfile and Docker Compose configuration for running the application inside a container.

### Prerequisites

- Docker Desktop
- Docker Compose
- WSL 2 backend on Windows (recommended)

### 1. Build and start the container

From the project root:

```powershell
docker compose up -d --build
```

### 2. Check container status

```powershell
docker compose ps
```

### 3. Check application health

```powershell
docker inspect --format '{{.State.Health.Status}}' (docker compose ps -q snapclass)
```

The expected health status is:

```text
healthy
```

### 4. Access SnapClass

Open:

```text
http://localhost:8501
```

### 5. View container logs

```powershell
docker compose logs -f snapclass
```

### 6. Stop the application

```powershell
docker compose down
```

The Docker Compose configuration includes:

- Persistent storage for pretrained models
- Read-only Streamlit configuration mount
- Automatic container restart policy
- Docker health checks
- Log rotation with a 10 MB maximum log file size and three retained files
- Init process for proper process management
- Dropped Linux capabilities
- `no-new-privileges` security option
- Container process limit of 256

## CI Pipeline

SnapClass uses GitHub Actions to automate validation and security checks whenever changes are pushed or pull requests are opened.

The CI workflow contains three jobs:

| Job | Purpose |
|---|---|
| Python Validation | Runs automated tests and Python compilation checks |
| Docker Build | Builds the Docker image using BuildKit and GitHub Actions layer caching |
| Security Scan | Builds the image and scans it using Trivy |

### Python Validation

- Sets up Python 3.11
- Installs the required test dependencies
- Runs the pytest test suite
- Checks Python compilation using `compileall`

### Docker Build

- Sets up Docker Buildx
- Builds the application image
- Uses GitHub Actions cache to improve build efficiency

### Security Scanning

Trivy scans the Docker image for operating system and library vulnerabilities.

The workflow checks:

- HIGH vulnerabilities
- CRITICAL vulnerabilities
- Ignores vulnerabilities without available fixes

The pipeline fails when qualifying vulnerabilities are detected.

## Dependency Automation

Dependabot is configured through `.github/dependabot.yml`.

It checks for dependency updates on a weekly schedule for:

- Python packages managed through
