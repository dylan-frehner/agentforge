# AgentForge API Documentation

## Base URL

- Development: `http://localhost:8000`
- Production: `https://api.agentforge.com`

## Authentication

Most endpoints require authentication. Include the JWT token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## Endpoints

### Health Check

**GET** `/health`

Check API health status.

**Response:**
```json
{
  "status": "healthy"
}
```

### Agents

#### List Agents

**GET** `/api/v1/agents`

List all agents for the authenticated user.

**Response:**
```json
{
  "agents": [
    {
      "id": "uuid",
      "name": "agent-name",
      "description": "Agent description",
      "created_at": "2025-01-15T00:00:00Z"
    }
  ]
}
```

#### Create Agent

**POST** `/api/v1/agents`

Create a new agent.

**Request Body:**
```json
{
  "name": "agent-name",
  "description": "Agent description",
  "config": {
    "model": "gpt-4",
    "temperature": 0.7
  }
}
```

#### Get Agent

**GET** `/api/v1/agents/{agent_id}`

Get agent details.

#### Execute Agent

**POST** `/api/v1/agents/{agent_id}/execute`

Execute an agent with a given goal.

**Request Body:**
```json
{
  "goal": "Your goal here",
  "context": {}
}
```

### Executions

#### List Executions

**GET** `/api/v1/executions`

List agent executions.

#### Get Execution

**GET** `/api/v1/executions/{execution_id}`

Get execution details and logs.

### Tools

#### List Tools

**GET** `/api/v1/tools`

List available tools.

#### Register Tool

**POST** `/api/v1/tools`

Register a new tool.

---

*Full API documentation available at `/docs` when the API server is running.*
