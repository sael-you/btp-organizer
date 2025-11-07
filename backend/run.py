import os
from app import create_app, db

app = create_app(os.getenv('FLASK_ENV', 'development'))

@app.shell_context_processor
def make_shell_context():
    """Make database and models available in shell"""
    from app.models import User, Project, Task, Expense, Budget
    return {
        'db': db,
        'User': User,
        'Project': Project,
        'Task': Task,
        'Expense': Expense,
        'Budget': Budget
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
