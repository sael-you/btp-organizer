from app import db
from datetime import datetime

class Budget(db.Model):
    """Budget model for tracking allocated vs spent amounts by category"""
    __tablename__ = 'budgets'

    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # land, permits, materials, labor, equipment, other
    allocated_amount = db.Column(db.Numeric(12, 2), nullable=False)
    spent_amount = db.Column(db.Numeric(12, 2), default=0.0)
    currency = db.Column(db.String(3), default='MAD')
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        """Convert budget to dictionary"""
        allocated = float(self.allocated_amount)
        spent = float(self.spent_amount)
        remaining = allocated - spent
        utilization = (spent / allocated * 100) if allocated > 0 else 0

        return {
            'id': self.id,
            'project_id': self.project_id,
            'category': self.category,
            'allocated_amount': allocated,
            'spent_amount': spent,
            'remaining_amount': remaining,
            'utilization_percentage': round(utilization, 2),
            'is_over_budget': spent > allocated,
            'currency': self.currency,
            'notes': self.notes,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

    def __repr__(self):
        return f'<Budget {self.category}: {self.allocated_amount} {self.currency}>'
