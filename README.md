# BTP Organizer - Building Project Management System

A comprehensive web application for organizing and managing the steps, costs, and follow-up of building and construction projects in Morocco.

## Features

- **Project Management**: Track multiple building projects with tasks and milestones
- **Expense Tracking**: Monitor costs across categories (land, permits, materials, labor, etc.)
- **Budget Management**: Create budgets, forecasts, and compare actual vs. planned expenses
- **Moroccan Specifics**: Support for MAD currency, Moroccan tax calculations
- **Financial Calculators**: Mortgage and ROI calculators
- **Reminders**: Automated notifications for important deadlines
- **Multi-user Support**: Manage projects with different stakeholders

## Architecture

### Technology Stack

**Backend**:
- Python 3.9+
- Flask (Web framework)
- SQLAlchemy (ORM)
- PostgreSQL (Database)
- Flask-JWT-Extended (Authentication)
- Flask-CORS (Cross-origin support)

**Frontend**:
- React 18
- React Router (Navigation)
- Axios (API calls)
- Recharts (Data visualization)
- Tailwind CSS (Styling)

### Project Structure

```
btp-organizer/
├── backend/
│   ├── app/
│   │   ├── __init__.py          # Flask app initialization
│   │   ├── models/              # Database models
│   │   │   ├── __init__.py
│   │   │   ├── project.py       # Project model
│   │   │   ├── task.py          # Task and milestone models
│   │   │   ├── expense.py       # Expense tracking
│   │   │   ├── budget.py        # Budget management
│   │   │   └── user.py          # User authentication
│   │   ├── routes/              # API endpoints
│   │   │   ├── __init__.py
│   │   │   ├── projects.py
│   │   │   ├── tasks.py
│   │   │   ├── expenses.py
│   │   │   ├── budgets.py
│   │   │   └── auth.py
│   │   ├── utils/               # Utility functions
│   │   │   ├── __init__.py
│   │   │   ├── moroccan_tax.py  # Moroccan tax calculators
│   │   │   ├── calculators.py   # Mortgage/ROI calculators
│   │   │   └── notifications.py # Reminder system
│   │   └── config.py            # Configuration
│   ├── migrations/              # Database migrations
│   ├── tests/                   # Backend tests
│   ├── requirements.txt
│   └── run.py                   # Application entry point
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/          # React components
│   │   │   ├── Dashboard.jsx
│   │   │   ├── ProjectList.jsx
│   │   │   ├── ProjectDetail.jsx
│   │   │   ├── TaskManager.jsx
│   │   │   ├── ExpenseTracker.jsx
│   │   │   ├── BudgetView.jsx
│   │   │   └── Calculators.jsx
│   │   ├── services/            # API service layer
│   │   │   └── api.js
│   │   ├── utils/               # Frontend utilities
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml           # Docker setup
├── .env.example                 # Environment variables template
└── README.md
```

### Database Schema

**Projects**:
- id, name, description, location, start_date, end_date, status, total_budget

**Tasks**:
- id, project_id, title, description, status, priority, due_date, completed_date

**Expenses**:
- id, project_id, category, description, amount_mad, date, payment_method, receipt_url

**Budgets**:
- id, project_id, category, allocated_amount, spent_amount

**Users**:
- id, email, password_hash, name, role

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js 16+
- PostgreSQL 13+

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Set up database
export DATABASE_URL="postgresql://user:password@localhost/btp_organizer"
flask db upgrade

# Run development server
python run.py
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

### Environment Variables

Create a `.env` file in the backend directory:

```
FLASK_APP=run.py
FLASK_ENV=development
DATABASE_URL=postgresql://user:password@localhost/btp_organizer
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
```

## API Endpoints

### Projects
- `GET /api/projects` - List all projects
- `POST /api/projects` - Create new project
- `GET /api/projects/<id>` - Get project details
- `PUT /api/projects/<id>` - Update project
- `DELETE /api/projects/<id>` - Delete project

### Tasks
- `GET /api/projects/<id>/tasks` - List project tasks
- `POST /api/projects/<id>/tasks` - Create task
- `PUT /api/tasks/<id>` - Update task
- `DELETE /api/tasks/<id>` - Delete task

### Expenses
- `GET /api/projects/<id>/expenses` - List project expenses
- `POST /api/projects/<id>/expenses` - Create expense
- `GET /api/expenses/summary` - Get expense summary

### Budgets
- `GET /api/projects/<id>/budgets` - Get project budgets
- `POST /api/projects/<id>/budgets` - Create budget category
- `PUT /api/budgets/<id>` - Update budget

### Utilities
- `POST /api/calculators/mortgage` - Calculate mortgage
- `POST /api/calculators/roi` - Calculate ROI
- `GET /api/tax/vat` - Get Moroccan VAT calculation

## Moroccan Specific Features

- **Currency**: All amounts in Moroccan Dirham (MAD)
- **VAT**: 20% standard rate, 14% for construction materials
- **Tax Calculations**: Built-in calculators for common construction taxes
- **Language**: Support for French and Arabic (future)

## License

MIT
