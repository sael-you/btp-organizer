from app import db
from datetime import datetime

class Project(db.Model):
    """Project model for building projects"""
    __tablename__ = 'projects'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    location = db.Column(db.String(200))
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    status = db.Column(db.String(20), default='planning')  # planning, in_progress, on_hold, completed
    total_budget = db.Column(db.Numeric(15, 2), default=0.0)
    currency = db.Column(db.String(3), default='MAD')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    tasks = db.relationship('Task', backref='project', lazy='dynamic', cascade='all, delete-orphan')
    expenses = db.relationship('Expense', backref='project', lazy='dynamic', cascade='all, delete-orphan')
    budgets = db.relationship('Budget', backref='project', lazy='dynamic', cascade='all, delete-orphan')

    def to_dict(self, include_stats=False):
        """Convert project to dictionary"""
        data = {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'description': self.description,
            'location': self.location,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'status': self.status,
            'total_budget': float(self.total_budget),
            'currency': self.currency,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

        if include_stats:
            total_expenses = sum(float(e.amount) for e in self.expenses)
            completed_tasks = self.tasks.filter_by(status='completed').count()
            total_tasks = self.tasks.count()

            data['stats'] = {
                'total_expenses': total_expenses,
                'remaining_budget': float(self.total_budget) - total_expenses,
                'budget_utilization': (total_expenses / float(self.total_budget) * 100) if self.total_budget > 0 else 0,
                'completed_tasks': completed_tasks,
                'total_tasks': total_tasks,
                'completion_rate': (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
            }

        return data

    def __repr__(self):
        return f'<Project {self.name}>'
