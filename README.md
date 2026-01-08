# ABAC Banking Application

A test banking application demonstrating Attribute-Based Access Control (ABAC) with fine-grained authorization patterns. This application serves as a test bed for policy mining tools to discover and extract authorization policies from real-world scenarios.

## Features

- Fine-grained ABAC authorization based on user, resource, action, and environmental attributes
- Realistic banking operations (deposits, withdrawals, transfers, account management)
- Multiple user roles (tellers, branch managers, loan officers, auditors, customers)
- Comprehensive authorization decision logging for policy mining
- REST API for banking operations and policy discovery
- Deployable to Heroku

## Project Structure

```
.
├── app/
│   ├── models/          # Data models (User, Account, Transaction)
│   ├── authorization/   # Authorization engine and rules
│   ├── api/            # Flask REST API endpoints
│   └── main.py         # Application entry point
├── tests/
│   ├── unit/           # Unit tests
│   └── property/       # Property-based tests
├── requirements.txt    # Python dependencies
├── Procfile           # Heroku deployment configuration
└── README.md          # This file
```

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd abac-banking-app

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Running Locally

```bash
# Set environment variables (optional)
export PORT=5000
export DEBUG=true

# Run the application
python app/main.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### User Management

**POST /api/users** - Create a new user
```json
{
  "name": "John Doe",
  "attributes": {
    "department": "teller",
    "seniority": "mid",
    "location": {
      "branch": "branch_001",
      "region": "west",
      "country": "USA"
    },
    "clearance_level": 3
  }
}
```

**GET /api/users/:id** - Get user by ID

### Account Management

**POST /api/accounts** - Create a new account
```json
{
  "attributes": {
    "type": "checking",
    "balance": 1000.0,
    "owner": "user_123",
    "branch": "branch_001",
    "status": "active"
  }
}
```

**GET /api/accounts/:id** - Get account by ID

### Transactions

**POST /api/transactions** - Execute a transaction (with authorization)
```json
{
  "user_id": "user_123",
  "account_id": "account_456",
  "action": "withdrawal",
  "amount": 500.0,
  "business_hours": true
}
```

### Policy Discovery

**GET /api/decisions** - Query authorization decision logs
- Query params: `userId`, `actionType`, `decision`

**GET /api/decisions/statistics** - Get decision statistics

**GET /api/decisions/export** - Export logs as JSON

**GET /api/schema** - Get attribute schemas

### Health Check

**GET /health** - Health check endpoint

## Deployment to Heroku

```bash
# Login to Heroku
heroku login

# Create Heroku app
heroku create your-app-name

# Deploy
git push heroku main

# Open the app
heroku open
```

## Testing

```bash
# Run all tests
pytest

# Run unit tests only
pytest tests/unit/

# Run property tests only
pytest tests/property/

# Run with coverage
pytest --cov=app tests/
```

## Policy Mining Integration

This application is designed to support policy mining tools. The decision log API provides:

1. **Structured decision logs** - All authorization decisions with full attribute context
2. **Attribute schemas** - Available attributes and their possible values
3. **Statistics** - Permit/deny rates by user type and action type
4. **JSON export** - Complete decision logs for external analysis

### Example: Querying Decision Logs

```bash
# Get all decisions
curl http://localhost:5000/api/decisions

# Get decisions for a specific user
curl http://localhost:5000/api/decisions?userId=user123

# Get statistics
curl http://localhost:5000/api/decisions/statistics

# Export all logs
curl http://localhost:5000/api/decisions/export > decisions.json
```

## Authorization Rules

The system implements several authorization rules based on attributes:

- **Tellers** can perform small transactions (< $5000) on accounts at their branch
- **Branch Managers** can approve larger transactions and freeze accounts at their branch
- **Loan Officers** can approve loans up to limits based on seniority
- **Auditors** can view all accounts but cannot modify them
- **Account Owners** can perform operations on their own accounts with limits
- **Environmental rules** restrict high-risk transactions outside business hours

## License

MIT
