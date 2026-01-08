# Design Document: ABAC Banking Application

## Overview

The ABAC Banking Application is a test system designed to demonstrate fine-grained Attribute-Based Access Control in a realistic banking context. The system implements authorization decisions based on multiple attribute types (user, resource, action, environmental) and provides comprehensive logging for policy mining tools to discover authorization patterns.

The application exposes a REST API for banking operations and policy discovery, deployable to Heroku and hosted on GitHub for easy access by policy mining tools.

## Architecture

### High-Level Architecture

```
┌─────────────────┐
│   HTTP API      │ ← REST endpoints for banking operations
│   (Express)     │
└────────┬────────┘
         │
┌────────▼────────┐
│  Authorization  │ ← ABAC evaluation engine
│     Engine      │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
┌───▼───┐ ┌──▼──────┐
│ Data  │ │ Decision│ ← Logs for policy mining
│ Layer │ │   Log   │
└───────┘ └─────────┘
```

### Technology Stack

- **Runtime**: Node.js
- **Web Framework**: Express.js
- **Data Storage**: In-memory (with JSON persistence for demo purposes)
- **Deployment**: Heroku
- **Version Control**: GitHub

### Component Responsibilities

1. **HTTP API Layer**: Handles incoming requests, validates input, returns responses
2. **Authorization Engine**: Evaluates ABAC policies based on attributes
3. **Data Layer**: Manages users, accounts, and transactions
4. **Decision Logger**: Records authorization decisions with full context
5. **Policy Discovery API**: Exposes logs and schemas for mining tools

## Components and Interfaces

### 1. User Model

```typescript
interface User {
  id: string;
  name: string;
  attributes: {
    department: 'teller' | 'loan_officer' | 'branch_manager' | 'auditor' | 'customer_service' | 'customer';
    seniority: 'junior' | 'mid' | 'senior' | 'executive';
    location: {
      branch: string;
      region: string;
      country: string;
    };
    clearanceLevel: number; // 1-5
  };
}
```

### 2. Account Model

```typescript
interface Account {
  id: string;
  attributes: {
    type: 'checking' | 'savings' | 'loan' | 'investment' | 'business';
    balance: number;
    owner: string; // user id
    branch: string;
    status: 'active' | 'frozen' | 'under_review' | 'closed';
  };
}
```

### 3. Transaction Model

```typescript
interface Transaction {
  id: string;
  attributes: {
    type: 'deposit' | 'withdrawal' | 'transfer' | 'view_balance' | 'view_history' | 
          'freeze_account' | 'close_account' | 'approve_loan';
    amount?: number;
    timestamp: Date;
    sourceAccount?: string;
    targetAccount?: string;
  };
}
```

### 4. Authorization Request

```typescript
interface AuthorizationRequest {
  user: User;
  action: string;
  resource: Account;
  environment: {
    timestamp: Date;
    ipAddress?: string;
    location?: string;
    businessHours: boolean;
  };
  actionAttributes: {
    amount?: number;
    type: string;
  };
}
```

### 5. Authorization Decision

```typescript
interface AuthorizationDecision {
  decision: 'permit' | 'deny';
  reason: string;
  evaluatedRules: string[];
  timestamp: Date;
  request: AuthorizationRequest;
}
```

### 6. Authorization Engine Interface

```typescript
interface AuthorizationEngine {
  evaluate(request: AuthorizationRequest): AuthorizationDecision;
  addRule(rule: AuthorizationRule): void;
  getRules(): AuthorizationRule[];
}

interface AuthorizationRule {
  id: string;
  name: string;
  condition: (request: AuthorizationRequest) => boolean;
  priority: number;
}
```

### 7. Decision Logger Interface

```typescript
interface DecisionLogger {
  log(decision: AuthorizationDecision): void;
  query(filters: LogQueryFilters): AuthorizationDecision[];
  getStatistics(): DecisionStatistics;
  exportLogs(format: 'json'): string;
}

interface LogQueryFilters {
  userId?: string;
  actionType?: string;
  decision?: 'permit' | 'deny';
  startTime?: Date;
  endTime?: Date;
}

interface DecisionStatistics {
  totalDecisions: number;
  permitRate: number;
  denyRate: number;
  byUserDepartment: Record<string, number>;
  byActionType: Record<string, number>;
}
```

### 8. REST API Endpoints

```
POST   /api/users                    - Create user
GET    /api/users/:id                - Get user
POST   /api/accounts                 - Create account
GET    /api/accounts/:id             - Get account
POST   /api/transactions             - Execute transaction (with authorization)
GET    /api/decisions                - Query decision logs
GET    /api/decisions/statistics     - Get decision statistics
GET    /api/decisions/export         - Export logs as JSON
GET    /api/schema                   - Get attribute schemas
GET    /health                       - Health check
```

## Data Models

### Authorization Rules

The system implements authorization rules as functions that evaluate attribute conditions. Rules are organized by priority and evaluated in order.

**Example Rules:**

1. **Teller Small Transaction Rule**
   - Condition: user.department == 'teller' AND user.location.branch == account.branch AND action.type IN ['deposit', 'withdrawal'] AND action.amount < 5000
   - Decision: permit

2. **Branch Manager Account Freeze Rule**
   - Condition: user.department == 'branch_manager' AND user.location.branch == account.branch AND action.type == 'freeze_account'
   - Decision: permit

3. **Loan Officer Approval Rule**
   - Condition: user.department == 'loan_officer' AND action.type == 'approve_loan' AND action.amount < (user.seniority == 'senior' ? 100000 : 50000)
   - Decision: permit

4. **Auditor Read-Only Rule**
   - Condition: user.department == 'auditor' AND action.type IN ['view_balance', 'view_history']
   - Decision: permit

5. **Account Owner Rule**
   - Condition: user.id == account.owner AND action.type IN ['deposit', 'withdrawal', 'view_balance', 'view_history'] AND action.amount < 10000
   - Decision: permit

6. **After Hours High-Risk Rule**
   - Condition: environment.businessHours == false AND action.amount > 10000
   - Decision: deny

7. **Cross-Branch Restriction Rule**
   - Condition: user.department IN ['teller', 'customer_service'] AND user.location.branch != account.branch
   - Decision: deny

### Attribute Schemas

The system exposes schemas describing all available attributes and their possible values:

```typescript
interface AttributeSchema {
  userAttributes: {
    department: string[];
    seniority: string[];
    location: {
      branch: string;
      region: string;
      country: string;
    };
    clearanceLevel: { min: number; max: number };
  };
  accountAttributes: {
    type: string[];
    status: string[];
    balance: { type: 'number' };
    owner: { type: 'string' };
    branch: { type: 'string' };
  };
  actionAttributes: {
    type: string[];
    amount: { type: 'number' };
  };
  environmentAttributes: {
    businessHours: { type: 'boolean' };
    timestamp: { type: 'date' };
  };
}
```

## Error Handling

### Error Types

1. **ValidationError**: Invalid input data (400)
2. **AuthorizationError**: Access denied (403)
3. **NotFoundError**: Resource not found (404)
4. **ServerError**: Internal server error (500)

### Error Response Format

```typescript
interface ErrorResponse {
  error: {
    code: string;
    message: string;
    details?: any;
  };
}
```

### Error Handling Strategy

- All API endpoints validate input and return appropriate error codes
- Authorization failures return 403 with reason in response
- Invalid requests return 400 with validation details
- Server errors return 500 with generic message (no internal details exposed)
- All errors are logged for debugging

## Testing Strategy

The system will use a dual testing approach:

### Unit Tests

Unit tests will verify:
- Individual authorization rule evaluation
- Data model validation
- API endpoint input validation
- Decision logger query functionality
- Specific edge cases (empty inputs, boundary values)
- Error conditions and error response formats

### Property-Based Tests

Property-based tests will verify universal properties across randomized inputs:
- Authorization decisions are consistent for identical requests
- Decision logs accurately reflect authorization requests
- Attribute schemas match actual attribute usage
- Statistics calculations are correct across all decision sets
- JSON export/import preserves decision data

Each property test will run a minimum of 100 iterations to ensure comprehensive coverage across the input space.

### Testing Framework

- **Unit Testing**: Jest
- **Property-Based Testing**: fast-check (JavaScript property testing library)
- **API Testing**: Supertest (for HTTP endpoint testing)

### Test Organization

```
tests/
  unit/
    authorization-engine.test.ts
    decision-logger.test.ts
    models.test.ts
    api-validation.test.ts
  property/
    authorization-consistency.property.test.ts
    decision-logging.property.test.ts
    statistics.property.test.ts
  integration/
    api-endpoints.test.ts
```


## Correctness Properties

A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.

### Property 1: User Attribute Round-Trip

*For any* valid user with attributes (department, seniority, location, clearance level), creating that user and then retrieving it should return a user with equivalent attributes.

**Validates: Requirements 1.1, 1.5**

### Property 2: User ID Uniqueness

*For any* set of created users, all user IDs should be unique.

**Validates: Requirements 1.2**

### Property 3: Account Attribute Round-Trip

*For any* valid account with attributes (type, balance, owner, branch, status), creating that account and then retrieving it should return an account with equivalent attributes.

**Validates: Requirements 2.1, 2.5**

### Property 4: Balance Update Consistency

*For any* account and any valid transaction that modifies balance, executing the transaction should result in the account balance changing by the expected amount.

**Validates: Requirements 2.4**

### Property 5: Transaction Timestamp Recording

*For any* transaction attempt, the system should record a timestamp that is within a reasonable time window of the actual attempt time.

**Validates: Requirements 3.4**

### Property 6: Authorized Transaction Execution

*For any* transaction that receives a "permit" authorization decision, executing the transaction should update the relevant account attributes according to the transaction type.

**Validates: Requirements 3.5**

### Property 7: Authorization Attribute Sensitivity

*For any* authorization request, changing any attribute (user, resource, action, or environmental) should potentially affect the authorization decision, demonstrating that all attributes are considered.

**Validates: Requirements 4.1**

### Property 8: Attribute Comparison Rules

*For any* authorization request where user.location.branch matches account.branch, and another request where they don't match (all else equal), the authorization decisions should differ for actions that depend on branch matching.

**Validates: Requirements 4.2**

### Property 9: Threshold-Based Authorization

*For any* transaction with amount below a threshold and another with amount above the threshold (all else equal), the authorization decisions should differ when threshold rules apply.

**Validates: Requirements 4.3, 3.3**

### Property 10: Multi-Attribute Rule Evaluation

*For any* authorization request, the system should evaluate all applicable rules and return exactly one decision (permit or deny).

**Validates: Requirements 4.4, 4.5**

### Property 11: Time-Based Authorization

*For any* authorization request during business hours and the same request outside business hours, the authorization decisions may differ for time-sensitive operations.

**Validates: Requirements 5.1**

### Property 12: Environmental Attribute Impact

*For any* authorization request with different environmental attributes (location, risk level), the authorization decisions should reflect environmental context.

**Validates: Requirements 5.2, 5.4, 5.5**

### Property 13: Decision Logging Completeness

*For any* authorization decision made by the system, that decision should appear in the decision logs with a timestamp.

**Validates: Requirements 6.1**

### Property 14: Decision Log Attribute Completeness

*For any* logged authorization decision, the log entry should contain all user attributes, resource attributes, action attributes, and environmental attributes from the original request.

**Validates: Requirements 6.2, 6.3, 6.4, 8.4**

### Property 15: Decision Log Query Functionality

*For any* set of authorization decisions and any valid query filter, the query should return only decisions that match the filter criteria.

**Validates: Requirements 6.5**

### Property 16: Decision Log Export Round-Trip

*For any* set of authorization decisions, exporting them to JSON and parsing the JSON should produce equivalent decision data.

**Validates: Requirements 8.5**

### Property 17: Statistics Accuracy

*For any* set of authorization decisions, the calculated statistics (permit rate, deny rate, counts by user type, counts by action type) should accurately reflect the actual decision data.

**Validates: Requirements 8.3**

### Property 18: Structured Log Format

*For any* query to the decision log API, the returned data should be in valid structured JSON format with all required fields.

**Validates: Requirements 8.1**

### Property 19: HTTP API Endpoint Availability

*For any* valid HTTP request to an API endpoint (users, accounts, transactions, decisions, schema), the endpoint should respond with an appropriate HTTP status code and valid JSON response.

**Validates: Requirements 9.4, 9.7**
