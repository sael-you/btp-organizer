from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.project import Project
from app.models.budget import Budget
from app.models.expense import Expense
from sqlalchemy import func

bp = Blueprint('budgets', __name__, url_prefix='/api')

@bp.route('/projects/<int:project_id>/budgets', methods=['GET'])
@jwt_required()
def get_budgets(project_id):
    """Get all budgets for a project"""
    user_id = get_jwt_identity()
    project = Project.query.filter_by(id=project_id, user_id=user_id).first()

    if not project:
        return jsonify({'error': 'Project not found'}), 404

    budgets = Budget.query.filter_by(project_id=project_id).all()
    return jsonify([b.to_dict() for b in budgets]), 200

@bp.route('/projects/<int:project_id>/budgets', methods=['POST'])
@jwt_required()
def create_budget(project_id):
    """Create a new budget category"""
    user_id = get_jwt_identity()
    project = Project.query.filter_by(id=project_id, user_id=user_id).first()

    if not project:
        return jsonify({'error': 'Project not found'}), 404

    data = request.get_json()

    if not data or not data.get('category') or not data.get('allocated_amount'):
        return jsonify({'error': 'Category and allocated amount are required'}), 400

    # Check if budget for this category already exists
    existing_budget = Budget.query.filter_by(project_id=project_id, category=data['category']).first()
    if existing_budget:
        return jsonify({'error': 'Budget for this category already exists'}), 400

    # Calculate current spent amount for this category
    spent_amount = db.session.query(func.sum(Expense.amount)).filter(
        Expense.project_id == project_id,
        Expense.category == data['category']
    ).scalar() or 0

    budget = Budget(
        project_id=project_id,
        category=data['category'],
        allocated_amount=data['allocated_amount'],
        spent_amount=spent_amount,
        currency=data.get('currency', 'MAD'),
        notes=data.get('notes')
    )

    db.session.add(budget)
    db.session.commit()

    return jsonify(budget.to_dict()), 201

@bp.route('/budgets/<int:budget_id>', methods=['PUT'])
@jwt_required()
def update_budget(budget_id):
    """Update a budget"""
    user_id = get_jwt_identity()
    budget = Budget.query.get(budget_id)

    if not budget:
        return jsonify({'error': 'Budget not found'}), 404

    # Verify user owns the project
    project = Project.query.filter_by(id=budget.project_id, user_id=user_id).first()
    if not project:
        return jsonify({'error': 'Unauthorized'}), 403

    data = request.get_json()

    if 'allocated_amount' in data:
        budget.allocated_amount = data['allocated_amount']
    if 'notes' in data:
        budget.notes = data['notes']

    db.session.commit()

    return jsonify(budget.to_dict()), 200

@bp.route('/budgets/<int:budget_id>', methods=['DELETE'])
@jwt_required()
def delete_budget(budget_id):
    """Delete a budget"""
    user_id = get_jwt_identity()
    budget = Budget.query.get(budget_id)

    if not budget:
        return jsonify({'error': 'Budget not found'}), 404

    # Verify user owns the project
    project = Project.query.filter_by(id=budget.project_id, user_id=user_id).first()
    if not project:
        return jsonify({'error': 'Unauthorized'}), 403

    db.session.delete(budget)
    db.session.commit()

    return jsonify({'message': 'Budget deleted successfully'}), 200
