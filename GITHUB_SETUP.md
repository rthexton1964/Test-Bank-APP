# GitHub Setup Instructions

## Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `abac-banking-app`
3. Description: `Test banking application with fine-grained ABAC authorization for policy mining`
4. Make it **Public**
5. Do NOT initialize with README, .gitignore, or license (we already have these)
6. Click "Create repository"

## Push to GitHub

After creating the repository, run these commands:

```bash
git remote add origin https://github.com/YOUR_USERNAME/abac-banking-app.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Repository is Ready!

Your ABAC Banking Application is now:
- ✓ Running locally on http://localhost:5050
- ✓ Ready to push to GitHub
- ✓ Ready to deploy to Heroku

## Quick Deploy to Heroku

```bash
# Login to Heroku
heroku login

# Create Heroku app
heroku create your-abac-banking-app

# Push to Heroku
git push heroku main

# Open the app
heroku open
```

## API Endpoints Available

- `GET /health` - Health check
- `POST /api/users` - Create user
- `GET /api/users/:id` - Get user
- `POST /api/accounts` - Create account
- `GET /api/accounts/:id` - Get account
- `POST /api/transactions` - Execute transaction
- `GET /api/decisions` - Query decision logs
- `GET /api/decisions/statistics` - Get statistics
- `GET /api/decisions/export` - Export logs
- `GET /api/schema` - Get attribute schemas

## For Policy Mining

The application logs all authorization decisions with full attribute context:
- User attributes (department, seniority, location, clearance)
- Resource attributes (account type, balance, owner, branch, status)
- Action attributes (type, amount)
- Environmental attributes (time, business hours, location)

Access decision logs at: `GET /api/decisions`
