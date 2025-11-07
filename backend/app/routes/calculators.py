from flask import Blueprint, request, jsonify
from app.utils.moroccan_tax import MoroccanTaxCalculator
from app.utils.calculators import FinancialCalculator

bp = Blueprint('calculators', __name__, url_prefix='/api/calculators')

@bp.route('/vat', methods=['POST'])
def calculate_vat():
    """Calculate VAT for an amount"""
    data = request.get_json()

    if not data or 'amount' not in data:
        return jsonify({'error': 'Amount is required'}), 400

    amount = data['amount']
    vat_rate = data.get('vat_rate', MoroccanTaxCalculator.VAT_STANDARD)

    result = MoroccanTaxCalculator.calculate_vat(amount, vat_rate)
    return jsonify(result), 200

@bp.route('/land-fees', methods=['POST'])
def calculate_land_fees():
    """Calculate land acquisition fees"""
    data = request.get_json()

    if not data or 'land_price' not in data:
        return jsonify({'error': 'Land price is required'}), 400

    result = MoroccanTaxCalculator.calculate_land_acquisition_fees(data['land_price'])
    return jsonify(result), 200

@bp.route('/permit-fees', methods=['POST'])
def calculate_permit_fees():
    """Calculate construction permit fees"""
    data = request.get_json()

    if not data or 'construction_area_m2' not in data:
        return jsonify({'error': 'Construction area is required'}), 400

    result = MoroccanTaxCalculator.calculate_construction_permit_fees(
        data['construction_area_m2'],
        data.get('zone_type', 'urban')
    )
    return jsonify(result), 200

@bp.route('/mortgage', methods=['POST'])
def calculate_mortgage():
    """Calculate mortgage payment"""
    data = request.get_json()

    if not data or 'principal' not in data or 'annual_rate' not in data or 'years' not in data:
        return jsonify({'error': 'Principal, annual rate, and years are required'}), 400

    result = FinancialCalculator.calculate_mortgage(
        data['principal'],
        data['annual_rate'],
        data['years']
    )
    return jsonify(result), 200

@bp.route('/mortgage-affordability', methods=['POST'])
def calculate_affordability():
    """Calculate mortgage affordability"""
    data = request.get_json()

    if not data or 'monthly_income' not in data:
        return jsonify({'error': 'Monthly income is required'}), 400

    result = FinancialCalculator.calculate_mortgage_affordability(
        data['monthly_income'],
        data.get('debt_ratio', 0.35)
    )
    return jsonify(result), 200

@bp.route('/roi', methods=['POST'])
def calculate_roi():
    """Calculate ROI for real estate investment"""
    data = request.get_json()

    if not data or 'initial_investment' not in data or 'annual_return' not in data or 'years' not in data:
        return jsonify({'error': 'Initial investment, annual return, and years are required'}), 400

    result = FinancialCalculator.calculate_roi(
        data['initial_investment'],
        data['annual_return'],
        data['years'],
        data.get('property_value_appreciation', 0.03)
    )
    return jsonify(result), 200

@bp.route('/construction-estimate', methods=['POST'])
def calculate_construction_estimate():
    """Estimate construction costs"""
    data = request.get_json()

    if not data or 'area_m2' not in data:
        return jsonify({'error': 'Construction area is required'}), 400

    result = FinancialCalculator.calculate_construction_cost_estimate(
        data['area_m2'],
        data.get('quality_level', 'medium')
    )
    return jsonify(result), 200
