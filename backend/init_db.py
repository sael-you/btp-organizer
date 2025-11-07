"""
Database initialization script
Run this to create the database tables and optionally add sample data
"""
import os
from app import create_app, db
from app.models import User, Project, Task, Expense, Budget
from datetime import datetime, timedelta

def init_database():
    """Initialize the database with tables"""
    app = create_app(os.getenv('FLASK_ENV', 'development'))

    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        print("Database tables created successfully!")

def add_sample_data():
    """Add sample data for testing (optional)"""
    app = create_app(os.getenv('FLASK_ENV', 'development'))

    with app.app_context():
        # Check if data already exists
        if User.query.first():
            print("Sample data already exists. Skipping...")
            return

        print("Adding sample data...")

        # Create a sample user
        user = User(
            email='demo@example.com',
            name='Demo User'
        )
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()

        # Create a sample project
        project = Project(
            user_id=user.id,
            name='Villa Construction - Casablanca',
            description='Construction of a 3-bedroom villa in Casablanca',
            location='Casablanca, Morocco',
            start_date=datetime.now().date(),
            end_date=(datetime.now() + timedelta(days=365)).date(),
            status='in_progress',
            total_budget=1500000,
            currency='MAD'
        )
        db.session.add(project)
        db.session.commit()

        # Create sample tasks
        tasks = [
            Task(
                project_id=project.id,
                title='Obtain Building Permit',
                description='Submit and obtain building permit from local authorities',
                status='completed',
                priority='high',
                task_type='milestone',
                due_date=datetime.now() + timedelta(days=30),
                completed_date=datetime.now() - timedelta(days=5)
            ),
            Task(
                project_id=project.id,
                title='Foundation Work',
                description='Excavation and foundation construction',
                status='in_progress',
                priority='high',
                task_type='task',
                due_date=datetime.now() + timedelta(days=60)
            ),
            Task(
                project_id=project.id,
                title='Wall Construction',
                description='Build walls and structure',
                status='pending',
                priority='medium',
                task_type='task',
                due_date=datetime.now() + timedelta(days=120)
            ),
        ]
        db.session.add_all(tasks)
        db.session.commit()

        # Create sample budgets
        budgets = [
            Budget(project_id=project.id, category='land', allocated_amount=500000, spent_amount=500000, currency='MAD'),
            Budget(project_id=project.id, category='permits', allocated_amount=50000, spent_amount=35000, currency='MAD'),
            Budget(project_id=project.id, category='materials', allocated_amount=600000, spent_amount=150000, currency='MAD'),
            Budget(project_id=project.id, category='labor', allocated_amount=300000, spent_amount=80000, currency='MAD'),
            Budget(project_id=project.id, category='equipment', allocated_amount=50000, spent_amount=20000, currency='MAD'),
        ]
        db.session.add_all(budgets)
        db.session.commit()

        # Create sample expenses
        expenses = [
            Expense(
                project_id=project.id,
                category='land',
                description='Land purchase',
                amount=500000,
                date=datetime.now().date() - timedelta(days=90),
                payment_method='bank_transfer',
                vat_rate=0,
                currency='MAD'
            ),
            Expense(
                project_id=project.id,
                category='permits',
                description='Building permit fees',
                amount=35000,
                date=datetime.now().date() - timedelta(days=60),
                payment_method='check',
                vat_rate=0,
                currency='MAD'
            ),
            Expense(
                project_id=project.id,
                category='materials',
                description='Cement and concrete',
                amount=75000,
                date=datetime.now().date() - timedelta(days=30),
                payment_method='bank_transfer',
                vat_rate=0.14,
                currency='MAD'
            ),
            Expense(
                project_id=project.id,
                category='materials',
                description='Steel reinforcement',
                amount=75000,
                date=datetime.now().date() - timedelta(days=20),
                payment_method='bank_transfer',
                vat_rate=0.14,
                currency='MAD'
            ),
            Expense(
                project_id=project.id,
                category='labor',
                description='Foundation work - labor costs',
                amount=80000,
                date=datetime.now().date() - timedelta(days=10),
                payment_method='cash',
                vat_rate=0.20,
                currency='MAD'
            ),
            Expense(
                project_id=project.id,
                category='equipment',
                description='Excavator rental',
                amount=20000,
                date=datetime.now().date() - timedelta(days=15),
                payment_method='cash',
                vat_rate=0.20,
                currency='MAD'
            ),
        ]

        for expense in expenses:
            expense.calculate_vat()

        db.session.add_all(expenses)
        db.session.commit()

        # Update budget spent amounts
        for budget in budgets:
            total_spent = db.session.query(db.func.sum(Expense.amount)).filter(
                Expense.project_id == project.id,
                Expense.category == budget.category
            ).scalar() or 0
            budget.spent_amount = total_spent

        db.session.commit()

        print("Sample data added successfully!")
        print(f"User: demo@example.com / password123")
        print(f"Project: {project.name}")

if __name__ == '__main__':
    init_database()

    # Optionally add sample data
    add_sample = input("\nDo you want to add sample data? (y/n): ").lower()
    if add_sample == 'y':
        add_sample_data()
