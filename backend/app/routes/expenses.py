from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.project import Project
from app.models.expense import Expense
from app.models.budget import Budget
from datetime import datetime
from sqlalchemy import func

bp = Blueprint('expenses', __name__, url_prefix='/api')

@bp.route('/projects/<int:project_id>/expenses', methods=['GET'])
@jwt_required()
def get_expenses(project_id):
    """Get all expenses for a project"""
    user_id = get_jwt_identity()
    project = Project.query.filter_by(id=project_id, user_id=user_id).first()

    if not project:
        return jsonify({'error': 'Project not found'}), 404

    expenses = Expense.query.filter_by(project_id=project_id).order_by(Expense.date.desc()).all()
    return jsonify([e.to_dict() for e in expenses]), 200

@bp.route('/projects/<int:project_id>/expenses', methods=['POST'])
@jwt_required()
def create_expense(project_id):
    """Create a new expense"""
    user_id = get_jwt_identity()
    project = Project.query.filter_by(id=project_id, user_id=user_id).first()

    if not project:
        return jsonify({'error': 'Project not found'}), 404

    data = request.get_json()

    if not data or not data.get('category') or not data.get('description') or not data.get('amount'):
        return jsonify({'error': 'Category, description, and amount are required'}), 400

    expense = Expense(
        project_id=project_id,
        category=data['category'],
        description=data['description'],
        amount=data['amount'],
        currency=data.get('currency', 'MAD'),
        date=datetime.fromisoformat(data['date']) if data.get('date') else datetime.utcnow(),
        payment_method=data.get('payment_method'),
        receipt_url=data.get('receipt_url'),
        vat_rate=data.get('vat_rate', 0.20),
        notes=data.get('notes')
    )

    # Calculate VAT
    expense.calculate_vat()

    db.session.add(expense)

    # Update budget spent amount for this category
    budget = Budget.query.filter_by(project_id=project_id, category=data['category']).first()
    if budget:
        budget.spent_amount = db.session.query(func.sum(Expense.amount)).filter(
            Expense.project_id == project_id,
            Expense.category == data['category']
        ).scalar() or 0

    db.session.commit()

    return jsonify(expense.to_dict()), 201

@bp.route('/expenses/<int:expense_id>', methods=['PUT'])
@jwt_required()
def update_expense(expense_id):
    """Update an expense"""
    user_id = get_jwt_identity()
    expense = Expense.query.get(expense_id)

    if not expense:
        return jsonify({'error': 'Expense not found'}), 404

    # Verify user owns the project
    project = Project.query.filter_by(id=expense.project_id, user_id=user_id).first()
    if not project:
        return jsonify({'error': 'Unauthorized'}), 403

    data = request.get_json()
    old_category = expense.category

    if 'category' in data:
        expense.category = data['category']
    if 'description' in data:
        expense.description = data['description']
    if 'amount' in data:
        expense.amount = data['amount']
    if 'date' in data:
        expense.date = datetime.fromisoformat(data['date'])
    if 'payment_method' in data:
        expense.payment_method = data['payment_method']
    if 'receipt_url' in data:
        expense.receipt_url = data['receipt_url']
    if 'vat_rate' in data:
        expense.vat_rate = data['vat_rate']
    if 'notes' in data:
        expense.notes = data['notes']

    # Recalculate VAT
    expense.calculate_vat()

    # Update budget spent amounts
    for category in set([old_category, expense.category]):
        budget = Budget.query.filter_by(project_id=expense.project_id, category=category).first()
        if budget:
            budget.spent_amount = db.session.query(func.sum(Expense.amount)).filter(
                Expense.project_id == expense.project_id,
                Expense.category == category
            ).scalar() or 0

    db.session.commit()

    return jsonify(expense.to_dict()), 200

@bp.route('/expenses/<int:expense_id>', methods=['DELETE'])
@jwt_required()
def delete_expense(expense_id):
    """Delete an expense"""
    user_id = get_jwt_identity()
    expense = Expense.query.get(expense_id)

    if not expense:
        return jsonify({'error': 'Expense not found'}), 404

    # Verify user owns the project
    project = Project.query.filter_by(id=expense.project_id, user_id=user_id).first()
    if not project:
        return jsonify({'error': 'Unauthorized'}), 403

    category = expense.category
    project_id = expense.project_id

    db.session.delete(expense)

    # Update budget spent amount
    budget = Budget.query.filter_by(project_id=project_id, category=category).first()
    if budget:
        budget.spent_amount = db.session.query(func.sum(Expense.amount)).filter(
            Expense.project_id == project_id,
            Expense.category == category
        ).scalar() or 0

    db.session.commit()

    return jsonify({'message': 'Expense deleted successfully'}), 200

@bp.route('/expenses/summary', methods=['GET'])
@jwt_required()
def get_expense_summary():
    """Get expense summary across all projects"""
    user_id = get_jwt_identity()
    projects = Project.query.filter_by(user_id=user_id).all()
    project_ids = [p.id for p in projects]

    # Get total expenses by category
    expenses_by_category = db.session.query(
        Expense.category,
        func.sum(Expense.amount).label('total')
    ).filter(
        Expense.project_id.in_(project_ids)
    ).group_by(Expense.category).all()

    summary = {
        'total_expenses': sum(e.total for e in expenses_by_category),
        'by_category': [{'category': e.category, 'total': float(e.total)} for e in expenses_by_category]
    }

    return jsonify(summary), 200
