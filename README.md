# LDAP Authentication Service

A lightweight FastAPI-based microservice for LDAP/Active Directory authentication.

## Features

- LDAP/AD authentication
- Fast and async with FastAPI
- Modular architecture
- User information retrieval (displayName, OU)
- Clean error handling
- Type-safe with Pydantic models

## Architecture

```
app/
├── api/
│   └── routes.py          # API endpoints
├── core/
│   └── config.py          # Configuration management
├── schemas/
│   └── auth.py            # Pydantic models
├── services/
│   └── ldap_service.py    # LDAP business logic
└── main.py                # Application entry point
```

## Requirements

- Python 3.8+
- Access to an LDAP/Active Directory server
- Network connectivity to LDAP server

## Installation

1. **Clone the repository**
```bash
git clone https://github.com/RafaelZelak/LdapAuthApi.git
cd LdapAuthApi
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables**
```bash
cp .env.example .env (LINUX)
```

Edit `.env` with your LDAP server details:
```env
LDAP_HOST=your-ldap-server.domain.com
LDAP_PORT=389
LDAP_DOMAIN=domain.com
```

## Usage

### Starting the Server

**Development mode:**
```bash
uvicorn app.main:app --reload --port 9012
```

**Production mode:**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 9012 --workers 4
```

### API Endpoint

**POST** `/ldap/login/`

Authenticates a user against the LDAP server.

#### Request

```json
{
  "username": "username",
  "password": "password"
}
```

#### Response (Success - 200 OK)

```json
{
  "authenticated": true,
  "message": "Authentication successful",
  "user": {
    "username": "username",
    "displayName": "displayName",
    "ou": "ou"
  }
}
```

#### Response (Invalid Credentials - 401 Unauthorized)

```json
{
  "authenticated": false,
  "message": "Invalid username or password",
  "user": null
}
```

#### Response (Bad Request - 400 Bad Request)

```json
{
  "authenticated": false,
  "message": "Username and password are required",
  "user": null
}
```

#### Response (Server Error - 500 Internal Server Error)

```json
{
  "authenticated": false,
  "message": "An error occurred during LDAP authentication",
  "user": null
}
```

### Example Usage

**cURL:**
```bash
curl -X POST http://localhost:9012/ldap/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john.doe",
    "password": "SecurePassword123"
  }'
```

**Python:**
```python
import requests

response = requests.post(
    "http://localhost:9012/ldap/login/",
    json={
        "username": "john.doe",
        "password": "SecurePassword123"
    }
)

data = response.json()
if data["authenticated"]:
    print(f"Welcome, {data['user']['displayName']}!")
else:
    print(f"Authentication failed: {data['message']}")

```

