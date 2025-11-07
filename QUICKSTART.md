# Quick Start Guide

This guide will help you get the BTP Organizer application up and running quickly.

## Prerequisites

- Python 3.9 or higher
- Node.js 16 or higher
- PostgreSQL 13 or higher (or use SQLite for development)

## Option 1: Quick Start with SQLite (Easiest)

This method uses SQLite for the database (no PostgreSQL installation needed).

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python init_db.py
# When prompted, enter 'y' to add sample data

# Run the backend server
python run.py
```

The backend will be running at `http://localhost:5000`

### Frontend Setup

Open a new terminal:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Run the development server
npm run dev
```

The frontend will be running at `http://localhost:3000`

### Login

Use the sample account:
- Email: `demo@example.com`
- Password: `password123`

## Option 2: Using Docker (Recommended for Production)

This method uses Docker Compose to run everything in containers.

```bash
# Make sure Docker and Docker Compose are installed

# Build and start all services
docker-compose up --build

# In a new terminal, initialize the database
docker-compose exec backend python init_db.py
```

Access the application at `http://localhost:3000`

## Option 3: Using PostgreSQL

### Setup PostgreSQL

1. Install PostgreSQL
2. Create database and user:

```sql
CREATE DATABASE btp_organizer_db;
CREATE USER btp_user WITH PASSWORD 'btp_password';
GRANT ALL PRIVILEGES ON DATABASE btp_organizer_db TO btp_user;
```

### Backend Setup

```bash
cd backend

# Create .env file
cp ../.env.example .env

# Edit .env and set:
# DATABASE_URL=postgresql://btp_user:btp_password@localhost:5432/btp_organizer_db

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Initialize database
python init_db.py

# Run migrations (optional, if using Flask-Migrate)
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# Run the server
python run.py
```

### Frontend Setup

Same as Option 1 frontend setup.

## Testing the Application

Once both backend and frontend are running:

1. Open your browser to `http://localhost:3000`
2. Login with demo credentials (if you added sample data)
3. Explore the features:
   - Dashboard: View project overview
   - Projects: Create and manage projects
   - Calculators: Use Moroccan tax and financial calculators

## Project Features

### Dashboard
- View all projects at a glance
- See total budget and expenses
- Track active projects

### Projects
- Create new building projects
- Track project status (Planning, In Progress, On Hold, Completed)
- Set budgets and timelines
- View project details with tabs for:
  - Overview
  - Tasks and milestones
  - Expenses
  - Budget breakdown

### Calculators
- **Mortgage Calculator**: Calculate monthly payments and amortization
- **ROI Calculator**: Estimate return on investment for real estate
- **Land Fees Calculator**: Calculate Moroccan land acquisition fees
- **Construction Estimate**: Estimate construction costs based on area and quality

### Moroccan-Specific Features
- Currency: All amounts in MAD (Moroccan Dirham)
- VAT Rates:
  - 20% standard rate
  - 14% for construction materials
- Tax calculators for land acquisition fees, registration fees, etc.

## API Documentation

The backend API is available at `http://localhost:5000/api`

Key endpoints:
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login
- `GET /api/projects` - List projects
- `POST /api/projects` - Create project
- `GET /api/projects/{id}` - Get project details
- See README.md for full API documentation

## Troubleshooting

### Backend won't start
- Check Python version: `python --version` (should be 3.9+)
- Ensure virtual environment is activated
- Check database connection in .env file

### Frontend won't start
- Check Node version: `node --version` (should be 16+)
- Delete node_modules and reinstall: `rm -rf node_modules && npm install`
- Check that backend is running on port 5000

### Database errors
- For SQLite: Delete the .db file and run init_db.py again
- For PostgreSQL: Check connection string in .env
- Ensure database exists and user has permissions

## Next Steps

1. Create your own account (don't use demo account in production)
2. Start creating your first project
3. Set up budget categories
4. Add tasks and track expenses
5. Use calculators to plan your construction project

For more detailed information, see the main README.md file.
