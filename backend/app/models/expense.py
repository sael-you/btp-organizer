from app import db
from datetime import datetime

class Expense(db.Model):
    """Expense model for tracking project costs"""
    __tablename__ = 'expenses'

    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # land, permits, materials, labor, equipment, other
    description = db.Column(db.String(200), nullable=False)
    amount = db.Column(db.Numeric(12, 2), nullable=False)
    currency = db.Column(db.String(3), default='MAD')
    date = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    payment_method = db.Column(db.String(50))  # cash, check, bank_transfer, credit
    receipt_url = db.Column(db.String(500))
    vat_rate = db.Column(db.Numeric(5, 4), default=0.20)  # 20% or 14%
    vat_amount = db.Column(db.Numeric(12, 2))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def calculate_vat(self):
        """Calculate VAT amount"""
        if self.vat_rate:
            self.vat_amount = self.amount * self.vat_rate

    def to_dict(self):
        """Convert expense to dictionary"""
        return {
            'id': self.id,
            'project_id': self.project_id,
            'category': self.category,
            'description': self.description,
            'amount': float(self.amount),
            'currency': self.currency,
            'date': self.date.isoformat(),
            'payment_method': self.payment_method,
            'receipt_url': self.receipt_url,
            'vat_rate': float(self.vat_rate) if self.vat_rate else None,
            'vat_amount': float(self.vat_amount) if self.vat_amount else None,
            'total_with_vat': float(self.amount) + (float(self.vat_amount) if self.vat_amount else 0),
            'notes': self.notes,
            'created_at': self.created_at.isoformat()
        }

    def __repr__(self):
        return f'<Expense {self.description}: {self.amount} {self.currency}>'
