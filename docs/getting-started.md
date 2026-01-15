# Getting Started with AgentForge

Welcome to AgentForge! This guide will help you get started with development.

## Prerequisites

Make sure you have the following installed:

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- Git

## Quick Start

### 1. Clone and Setup

```bash
git clone https://github.com/yourusername/agentforge.git
cd agentforge
```

### 2. Start Infrastructure

```bash
docker-compose up -d
```

This starts PostgreSQL and Redis.

### 3. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your settings
uvicorn app.main:app --reload
```

### 4. Frontend Setup

```bash
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local with your settings
npm run dev
```

## Next Steps

1. Read the [Architecture](./architecture.md) documentation
2. Review the [Project Plan](../PROJECT_PLAN.md)
3. Check out the [API Documentation](./api.md)

## Development Workflow

See [QUICK_START.md](../QUICK_START.md) for detailed development workflow.

## Getting Help

- Check the documentation in `docs/`
- Review [PROJECT_PLAN.md](../PROJECT_PLAN.md)
- Open an issue on GitHub

---

Happy coding! 🚀
