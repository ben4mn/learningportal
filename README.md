# Learning Portal

A proof-of-concept learning management system demonstrating core e-learning functionality. Features include course creation, lesson organization, progress tracking, and user management. Built with a separated frontend/backend architecture and Docker support for easy deployment.

## Features

- Course and lesson management
- User progress tracking
- API-first backend design
- Docker Compose orchestration
- Comprehensive API test suite

## Tech Stack

Node.js, React, Docker, REST API

## Getting Started

### Prerequisites

- Docker and Docker Compose installed
- Node.js 18+ (for local development)
- Python 3.10+ (for backend development)

### Installation

```bash
# Clone the repository
git clone https://github.com/ben4mn/learningportal.git
cd learningportal

# For Docker deployment
docker-compose up -d

# For local backend development
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# For local frontend development
cd frontend
npm install
```

### Running

```bash
# Docker (recommended)
docker-compose up -d
# Access at http://localhost:8000

# Local backend
cd backend
uvicorn app.main:app --reload --port 8000

# Local frontend
cd frontend
npm start
# Access at http://localhost:3000
```

## License

MIT
