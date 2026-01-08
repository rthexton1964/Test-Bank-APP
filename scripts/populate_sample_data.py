"""Script to populate sample users and accounts for testing."""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.models.user import User, UserAttributes, Location
from app.models.account import Account, AccountAttributes
from app.models.datastore import DataStore


def populate_sample_data(datastore: DataStore):
    """Populate sample users and accounts."""
    
    # Sample users
    users_data = [
        # Tellers
        {
            'id': 'user_teller_001',
            'name': 'Alice Johnson',
            'department': 'teller',
            'seniority': 'junior',
            'branch': 'branch_001',
            'region': 'west',
            'country': 'USA',
            'clearance': 2
        },
        {
            'id': 'user_teller_002',
            'name': 'Bob Smith',
            'department': 'teller',
            'seniority': 'senior',
            'branch': 'branch_002',
            'region': 'east',
            'country': 'USA',
            'clearance': 3
        },
        # Branch Managers
        {
            'id': 'user_manager_001',
            'name': 'Carol Williams',
            'department': 'branch_manager',
            'seniority': 'senior',
            'branch': 'branch_001',
            'region': 'west',
            'country': 'USA',
            'clearance': 4
        },
        {
            'id': 'user_manager_002',
            'name': 'David Brown',
            'department': 'branch_manager',
            'seniority': 'executive',
            'branch': 'branch_002',
            'region': 'east',
            'country': 'USA',
            'clearance': 5
        },
        # Loan Officers
        {
            'id': 'user_loan_001',
            'name': 'Eve Davis',
            'department': 'loan_officer',
            'seniority': 'mid',
            'branch': 'branch_001',
            'region': 'west',
            'country': 'USA',
            'clearance': 3
        },
        {
            'id': 'user_loan_002',
            'name': 'Frank Miller',
            'department': 'loan_officer',
            'seniority': 'senior',
            'branch': 'branch_002',
            'region': 'east',
            'country': 'USA',
            'clearance': 4
        },
        # Auditors
        {
            'id': 'user_auditor_001',
            'name': 'Grace Wilson',
            'department': 'auditor',
            'seniority': 'senior',
            'branch': 'branch_001',
            'region': 'west',
            'country': 'USA',
            'clearance': 5
        },
        # Customers
        {
            'id': 'user_customer_001',
            'name': 'Henry Moore',
            'department': 'customer',
            'seniority': 'junior',
            'branch': 'branch_001',
            'region': 'west',
            'country': 'USA',
            'clearance': 1
        },
        {
            'id': 'user_customer_002',
            'name': 'Iris Taylor',
            'department': 'customer',
            'seniority': 'junior',
            'branch': 'branch_002',
            'region': 'east',
            'country': 'USA',
            'clearance': 1
        },
    ]
    
    # Create users
    for user_data in users_data:
        location = Location(
            branch=user_data['branch'],
            region=user_data['region'],
            country=user_data['country']
        )
        attributes = UserAttributes(
            department=user_data['department'],
            seniority=user_data['seniority'],
            location=location,
            clearance_level=user_data['clearance']
        )
        user = User(
            id=user_data['id'],
            name=user_data['name'],
            attributes=attributes
        )
        datastore.create_user(user)
        print(f"Created user: {user.name} ({user.id})")
    
    # Sample accounts
    accounts_data = [
        {
            'id': 'account_001',
            'type': 'checking',
            'balance': 5000.0,
            'owner': 'user_customer_001',
            'branch': 'branch_001',
            'status': 'active'
        },
        {
            'id': 'account_002',
            'type': 'savings',
            'balance': 15000.0,
            'owner': 'user_customer_001',
            'branch': 'branch_001',
            'status': 'active'
        },
        {
            'id': 'account_003',
            'type': 'checking',
            'balance': 3000.0,
            'owner': 'user_customer_002',
            'branch': 'branch_002',
            'status': 'active'
        },
        {
            'id': 'account_004',
            'type': 'business',
            'balance': 50000.0,
            'owner': 'user_customer_002',
            'branch': 'branch_002',
            'status': 'active'
        },
        {
            'id': 'account_005',
            'type': 'loan',
            'balance': -25000.0,
            'owner': 'user_customer_001',
            'branch': 'branch_001',
            'status': 'active'
        },
    ]
    
    # Create accounts
    for account_data in accounts_data:
        attributes = AccountAttributes(
            type=account_data['type'],
            balance=account_data['balance'],
            owner=account_data['owner'],
            branch=account_data['branch'],
            status=account_data['status']
        )
        account = Account(
            id=account_data['id'],
            attributes=attributes
        )
        datastore.create_account(account)
        print(f"Created account: {account.id} (type: {account.attributes.type}, balance: ${account.attributes.balance})")
    
    print(f"\nTotal users created: {len(datastore.users)}")
    print(f"Total accounts created: {len(datastore.accounts)}")


if __name__ == '__main__':
    datastore = DataStore()
    populate_sample_data(datastore)
