# Requirements Document

## Introduction

This document specifies requirements for a test banking application designed to demonstrate Attribute-Based Access Control (ABAC) with fine-grained authorization patterns. The system will implement realistic banking operations with authorization decisions based on multiple attributes (user attributes, resource attributes, environmental attributes, and action attributes) rather than simple role-based access. The application serves as a test bed for policy mining tools to discover and extract authorization policies from real-world scenarios.

## Glossary

- **ABAC_System**: The Attribute-Based Access Control authorization system that evaluates access requests
- **User**: An entity with attributes (department, seniority, location, clearance level) attempting to perform actions
- **Account**: A banking account resource with attributes (balance, type, owner, branch, status)
- **Transaction**: A financial operation with attributes (amount, type, timestamp, source, destination)
- **Policy_Miner**: External tool that analyzes authorization decisions to discover policies
- **Authorization_Decision**: A permit/deny decision with reasoning based on attribute evaluation
- **Attribute**: A property of a subject, resource, action, or environment used in access decisions

## Requirements

### Requirement 1: User Management with Attributes

**User Story:** As a system administrator, I want to create users with multiple attributes, so that authorization decisions can be based on fine-grained user characteristics.

#### Acceptance Criteria

1. WHEN creating a user, THE ABAC_System SHALL store user attributes including department, seniority level, location, and clearance level
2. WHEN a user is created, THE ABAC_System SHALL assign a unique identifier to that user
3. THE ABAC_System SHALL support users from multiple departments (teller, loan_officer, branch_manager, auditor, customer_service)
4. THE ABAC_System SHALL support seniority levels (junior, mid, senior, executive)
5. THE ABAC_System SHALL support location attributes (branch identifier, region, country)

### Requirement 2: Account Management with Resource Attributes

**User Story:** As a system administrator, I want accounts to have rich attribute sets, so that access control can consider account characteristics in authorization decisions.

#### Acceptance Criteria

1. WHEN creating an account, THE ABAC_System SHALL store account attributes including account type, balance, owner, branch, and status
2. THE ABAC_System SHALL support account types (checking, savings, loan, investment, business)
3. THE ABAC_System SHALL track account status (active, frozen, under_review, closed)
4. WHEN an account balance changes, THE ABAC_System SHALL update the balance attribute immediately
5. THE ABAC_System SHALL associate each account with a home branch location

### Requirement 3: Transaction Operations with Action Attributes

**User Story:** As a banking user, I want to perform various transaction operations, so that I can manage accounts according to my authorization level.

#### Acceptance Criteria

1. WHEN a user attempts a transaction, THE ABAC_System SHALL evaluate authorization based on transaction attributes (amount, type, timestamp)
2. THE ABAC_System SHALL support transaction types (deposit, withdrawal, transfer, view_balance, view_history, freeze_account, close_account, approve_loan)
3. WHEN a transaction amount exceeds defined thresholds, THE ABAC_System SHALL apply stricter authorization requirements
4. THE ABAC_System SHALL record the timestamp for each transaction attempt
5. WHEN a transaction is authorized, THE ABAC_System SHALL execute the operation and update relevant account attributes

### Requirement 4: Fine-Grained Authorization Evaluation

**User Story:** As a policy miner, I want authorization decisions based on multiple attribute combinations, so that I can discover complex authorization patterns.

#### Acceptance Criteria

1. WHEN evaluating an access request, THE ABAC_System SHALL consider user attributes, resource attributes, action attributes, and environmental attributes
2. THE ABAC_System SHALL support authorization rules based on attribute comparisons (user.location == account.branch)
3. THE ABAC_System SHALL support authorization rules based on attribute thresholds (transaction.amount < 10000)
4. THE ABAC_System SHALL support authorization rules based on attribute combinations (user.department == "teller" AND user.seniority == "senior" AND transaction.amount < 5000)
5. WHEN multiple authorization rules apply, THE ABAC_System SHALL evaluate all applicable rules and return a single decision

### Requirement 5: Environmental Context in Authorization

**User Story:** As a security officer, I want authorization decisions to consider environmental factors, so that access control adapts to contextual conditions.

#### Acceptance Criteria

1. WHEN evaluating authorization, THE ABAC_System SHALL consider time-based attributes (business hours, day of week)
2. WHEN evaluating authorization, THE ABAC_System SHALL consider location-based attributes (IP address, geographic location)
3. IF a high-risk transaction is attempted outside business hours, THEN THE ABAC_System SHALL apply additional authorization constraints
4. THE ABAC_System SHALL support risk level attributes (low, medium, high, critical) based on environmental context
5. WHEN environmental attributes indicate suspicious conditions, THE ABAC_System SHALL deny access or require additional verification

### Requirement 6: Authorization Decision Logging

**User Story:** As a policy miner, I want detailed logs of authorization decisions with attribute values, so that I can analyze patterns and extract policies.

#### Acceptance Criteria

1. WHEN an authorization decision is made, THE ABAC_System SHALL log the decision (permit/deny) with timestamp
2. WHEN logging a decision, THE ABAC_System SHALL record all user attributes involved in the evaluation
3. WHEN logging a decision, THE ABAC_System SHALL record all resource attributes involved in the evaluation
4. WHEN logging a decision, THE ABAC_System SHALL record all action attributes and environmental attributes involved
5. THE ABAC_System SHALL provide a query interface for retrieving authorization decision logs

### Requirement 7: Realistic Banking Scenarios

**User Story:** As a policy miner developer, I want diverse realistic banking scenarios, so that I can test policy discovery across various authorization patterns.

#### Acceptance Criteria

1. THE ABAC_System SHALL implement scenarios where tellers can view and perform small transactions on accounts at their branch
2. THE ABAC_System SHALL implement scenarios where branch managers can approve larger transactions and freeze accounts at their branch
3. THE ABAC_System SHALL implement scenarios where loan officers can approve loans up to limits based on their seniority
4. THE ABAC_System SHALL implement scenarios where auditors can view all accounts but cannot modify them
5. THE ABAC_System SHALL implement scenarios where account owners can perform operations on their own accounts with different limits than staff

### Requirement 8: Policy Discovery Support

**User Story:** As a policy miner, I want the system to expose authorization logic in a discoverable format, so that I can extract and formalize policies.

#### Acceptance Criteria

1. WHEN a policy miner queries the system, THE ABAC_System SHALL provide access to authorization decision logs in structured format
2. THE ABAC_System SHALL expose attribute schemas (available attributes and their possible values)
3. THE ABAC_System SHALL provide statistics on authorization decisions (permit rate, deny rate, by user type, by action type)
4. WHEN authorization rules are evaluated, THE ABAC_System SHALL record which specific attribute conditions were checked
5. THE ABAC_System SHALL support exporting decision logs in JSON format for external analysis

### Requirement 9: Deployment and Discoverability

**User Story:** As a developer, I want to deploy the application to Heroku and host the code on GitHub, so that the policy miner can discover and access the running system.

#### Acceptance Criteria

1. THE ABAC_System SHALL be deployable to Heroku with a single deployment command
2. THE ABAC_System SHALL include a Procfile for Heroku deployment configuration
3. THE ABAC_System SHALL be hosted in a GitHub repository with clear documentation
4. WHEN deployed to Heroku, THE ABAC_System SHALL expose HTTP endpoints for authorization operations
5. THE ABAC_System SHALL include a README with deployment instructions and API documentation
6. THE ABAC_System SHALL include environment variable configuration for deployment settings
7. WHEN accessed via HTTP, THE ABAC_System SHALL provide API endpoints for policy discovery and decision log retrieval
