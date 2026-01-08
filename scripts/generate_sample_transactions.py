"""Script to generate sample transactions for testing authorization."""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from datetime import datetime
from app.models.datastore import DataStore
from app.authorization.engine import AuthorizationEngine
from app.authorization.decision_logger import DecisionLogger
from app.authorization.banking_rules import create_all_banking_rules
from app.models.transaction_executor import TransactionExecutor
from app.authorization.models import Environment
from scripts.populate_sample_data import populate_sample_data


def generate_sample_transactions():
    """Generate sample transactions to exercise authorization rules."""
    
    # Initialize components
    datastore = DataStore()
    auth_engine = AuthorizationEngine()
    decision_logger = DecisionLogger()
    transaction_executor = TransactionExecutor(datastore, auth_engine, decision_logger)
    
    # Load rules
    for rule in create_all_banking_rules():
        auth_engine.add_rule(rule)
    
    # Populate sample data
    populate_sample_data(datastore)
    
    print("\n" + "="*60)
    print("GENERATING SAMPLE TRANSACTIONS")
    print("="*60 + "\n")
    
    # Business hours environment
    business_env = Environment(
        timestamp=datetime(2024, 1, 15, 10, 0, 0),  # Monday 10 AM
        business_hours=True
    )
    
    # After hours environment
    after_hours_env = Environment(
        timestamp=datetime(2024, 1, 15, 22, 0, 0),  # Monday 10 PM
        business_hours=False
    )
    
    # Test scenarios
    scenarios = [
        # Teller scenarios
        {
            'name': 'Teller small withdrawal at own branch (SHOULD PERMIT)',
            'user_id': 'user_teller_001',
            'account_id': 'account_001',
            'action': 'withdrawal',
            'amount': 500.0,
            'environment': business_env
        },
        {
            'name': 'Teller large withdrawal at own branch (SHOULD DENY - amount too high)',
            'user_id': 'user_teller_001',
            'account_id': 'account_001',
            'action': 'withdrawal',
            'amount': 6000.0,
            'environment': business_env
        },
        {
            'name': 'Teller withdrawal at different branch (SHOULD DENY - cross-branch)',
            'user_id': 'user_teller_001',
            'account_id': 'account_003',
            'action': 'withdrawal',
            'amount': 500.0,
            'environment': business_env
        },
        # Branch manager scenarios
        {
            'name': 'Manager large withdrawal at own branch (SHOULD PERMIT)',
            'user_id': 'user_manager_001',
            'account_id': 'account_001',
            'action': 'withdrawal',
            'amount': 10000.0,
            'environment': business_env
        },
        {
            'name': 'Manager freeze account at own branch (SHOULD PERMIT)',
            'user_id': 'user_manager_001',
            'account_id': 'account_002',
            'action': 'freeze_account',
            'amount': None,
            'environment': business_env
        },
        # Loan officer scenarios
        {
            'name': 'Mid-level loan officer approve small loan (SHOULD PERMIT)',
            'user_id': 'user_loan_001',
            'account_id': 'account_005',
            'action': 'approve_loan',
            'amount': 40000.0,
            'environment': business_env
        },
        {
            'name': 'Mid-level loan officer approve large loan (SHOULD DENY - exceeds limit)',
            'user_id': 'user_loan_001',
            'account_id': 'account_005',
            'action': 'approve_loan',
            'amount': 60000.0,
            'environment': business_env
        },
        {
            'name': 'Senior loan officer approve large loan (SHOULD PERMIT)',
            'user_id': 'user_loan_002',
            'account_id': 'account_005',
            'action': 'approve_loan',
            'amount': 80000.0,
            'environment': business_env
        },
        # Auditor scenarios
        {
            'name': 'Auditor view balance (SHOULD PERMIT)',
            'user_id': 'user_auditor_001',
            'account_id': 'account_001',
            'action': 'view_balance',
            'amount': None,
            'environment': business_env
        },
        {
            'name': 'Auditor attempt withdrawal (SHOULD DENY - read-only)',
            'user_id': 'user_auditor_001',
            'account_id': 'account_001',
            'action': 'withdrawal',
            'amount': 100.0,
            'environment': business_env
        },
        # Customer scenarios
        {
            'name': 'Customer withdraw from own account (SHOULD PERMIT)',
            'user_id': 'user_customer_001',
            'account_id': 'account_001',
            'action': 'withdrawal',
            'amount': 500.0,
            'environment': business_env
        },
        {
            'name': 'Customer large withdrawal from own account (SHOULD DENY - exceeds limit)',
            'user_id': 'user_customer_001',
            'account_id': 'account_001',
            'action': 'withdrawal',
            'amount': 12000.0,
            'environment': business_env
        },
        # Environmental scenarios
        {
            'name': 'Large transaction after hours (SHOULD DENY - environmental rule)',
            'user_id': 'user_manager_001',
            'account_id': 'account_001',
            'action': 'withdrawal',
            'amount': 15000.0,
            'environment': after_hours_env
        },
    ]
    
    # Execute scenarios
    for i, scenario in enumerate(scenarios, 1):
        print(f"{i}. {scenario['name']}")
        
        user = datastore.get_user(scenario['user_id'])
        account = datastore.get_account(scenario['account_id'])
        
        success, message, transaction = transaction_executor.execute_transaction(
            user=user,
            account=account,
            action=scenario['action'],
            amount=scenario['amount'],
            environment=scenario['environment']
        )
        
        print(f"   Result: {'✓ PERMITTED' if success else '✗ DENIED'}")
        print(f"   Message: {message}")
        print()
    
    # Print statistics
    print("="*60)
    print("AUTHORIZATION DECISION STATISTICS")
    print("="*60 + "\n")
    
    stats = decision_logger.get_statistics()
    print(f"Total decisions: {stats.total_decisions}")
    print(f"Permit rate: {stats.permit_rate:.1%}")
    print(f"Deny rate: {stats.deny_rate:.1%}")
    print(f"\nDecisions by department:")
    for dept, count in stats.by_user_department.items():
        print(f"  {dept}: {count}")
    print(f"\nDecisions by action type:")
    for action, count in stats.by_action_type.items():
        print(f"  {action}: {count}")
    
    print(f"\n✓ Generated {len(scenarios)} sample transactions")
    print(f"✓ Decision logs available for policy mining")


if __name__ == '__main__':
    generate_sample_transactions()
