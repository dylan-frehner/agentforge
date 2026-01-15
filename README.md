# AgentForge

> Production-ready agent runtime and orchestration platform for building, deploying, and monitoring AI agents at scale.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-blue.svg)](https://www.typescriptlang.org/)

## 🚀 Overview

AgentForge is a cloud-native platform that enables developers to build AI agents in minutes, not weeks. It provides:

- **Agent Runtime Engine** - Production-ready orchestration with task planning, tool-calling, and state management
- **Developer Experience** - Python SDK and web UI for building agents
- **Evaluation & Monitoring** - Built-in testing, A/B testing, and observability
- **SaaS Ready** - Multi-tenancy, billing, and team management

## 📋 Project Status

**Current Phase:** Planning & Setup  
**Timeline:** 16-20 weeks (part-time)  
**Goal:** Production SaaS product + Open-source portfolio

See [PROJECT_PLAN.md](./PROJECT_PLAN.md) for complete implementation roadmap.

## 🏗️ Architecture

```
Frontend (React) → API Gateway (FastAPI) → Agent Runtime Engine → Data Layer
```

- **Frontend:** React + TypeScript + Tailwind CSS
- **Backend:** Python + FastAPI + PostgreSQL + Redis
- **Infrastructure:** Docker + Kubernetes + Azure
- **Observability:** Prometheus + Grafana + OpenTelemetry

## 🛠️ Tech Stack

### Backend
- Python 3.11+
- FastAPI
- PostgreSQL
- Redis
- Celery

### Frontend
- React 18+
- TypeScript
- Tailwind CSS
- Material UI

### Infrastructure
- Docker
- Kubernetes
- Azure (Primary)
- Terraform

## 📦 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- PostgreSQL (or use Docker)
- Redis (or use Docker)

### Local Development

```bash
# Clone repository
git clone https://github.com/yourusername/agentforge.git
cd agentforge

# Start services
docker-compose up -d

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend setup (in new terminal)
cd frontend
npm install
npm run dev
```

## 📚 Documentation

- [Project Plan](./PROJECT_PLAN.md) - Complete implementation roadmap
- [Architecture](./docs/architecture.md) - System design details
- [API Reference](./docs/api.md) - API documentation
- [Getting Started](./docs/getting-started.md) - Quick start guide

## 🎯 Roadmap

- [x] Project planning and architecture
- [ ] Phase 1: Foundation & Core Runtime (Weeks 1-4)
- [ ] Phase 2: Developer Experience & Web UI (Weeks 5-8)
- [ ] Phase 3: Production Features & Infrastructure (Weeks 9-12)
- [ ] Phase 4: Evaluation & SaaS Features (Weeks 13-16)
- [ ] Phase 5: Launch & Growth (Weeks 17-20)

## 📄 License

MIT License - see [LICENSE](./LICENSE) file for details.

## 👤 Author

**Dylan Frehner**
- Email: hi@dylanfrehner.com
- Portfolio: [GitHub](https://github.com/yourusername)

## 🙏 Acknowledgments

Built with expertise in agent runtimes, RAG systems, and LLMOps.

---

**Note:** This project is in active development. See [PROJECT_PLAN.md](./PROJECT_PLAN.md) for detailed roadmap.
