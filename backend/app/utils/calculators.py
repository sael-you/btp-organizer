"""
Financial calculators for mortgage and ROI calculations
"""
import math

class FinancialCalculator:
    """Financial calculators for construction projects"""

    @staticmethod
    def calculate_mortgage(principal, annual_rate, years):
        """
        Calculate monthly mortgage payment using the formula:
        M = P * [r(1+r)^n] / [(1+r)^n - 1]

        Args:
            principal: Loan amount in MAD
            annual_rate: Annual interest rate (e.g., 0.05 for 5%)
            years: Loan duration in years

        Returns:
            dict with payment breakdown
        """
        monthly_rate = annual_rate / 12
        num_payments = years * 12

        if monthly_rate == 0:
            monthly_payment = principal / num_payments
        else:
            monthly_payment = principal * (monthly_rate * (1 + monthly_rate) ** num_payments) / \
                            ((1 + monthly_rate) ** num_payments - 1)

        total_payment = monthly_payment * num_payments
        total_interest = total_payment - principal

        # Generate amortization schedule (first year)
        schedule = []
        remaining_balance = principal

        for month in range(1, min(13, int(num_payments) + 1)):
            interest_payment = remaining_balance * monthly_rate
            principal_payment = monthly_payment - interest_payment
            remaining_balance -= principal_payment

            schedule.append({
                'month': month,
                'payment': round(monthly_payment, 2),
                'principal': round(principal_payment, 2),
                'interest': round(interest_payment, 2),
                'balance': round(remaining_balance, 2)
            })

        return {
            'loan_amount': round(principal, 2),
            'annual_rate': annual_rate,
            'monthly_rate': round(monthly_rate, 4),
            'loan_duration_years': years,
            'monthly_payment': round(monthly_payment, 2),
            'total_payment': round(total_payment, 2),
            'total_interest': round(total_interest, 2),
            'first_year_schedule': schedule,
            'currency': 'MAD'
        }

    @staticmethod
    def calculate_mortgage_affordability(monthly_income, debt_ratio=0.35):
        """
        Calculate maximum affordable mortgage based on income
        Typically, mortgage payment should not exceed 35% of monthly income

        Args:
            monthly_income: Monthly income in MAD
            debt_ratio: Maximum debt-to-income ratio (default 35%)

        Returns:
            dict with affordability analysis
        """
        max_monthly_payment = monthly_income * debt_ratio

        # Calculate maximum loan for different rates and terms
        scenarios = []
        for rate in [0.04, 0.05, 0.06]:  # 4%, 5%, 6%
            for years in [15, 20, 25]:
                monthly_rate = rate / 12
                num_payments = years * 12

                if monthly_rate > 0:
                    max_loan = max_monthly_payment * ((1 + monthly_rate) ** num_payments - 1) / \
                              (monthly_rate * (1 + monthly_rate) ** num_payments)
                else:
                    max_loan = max_monthly_payment * num_payments

                scenarios.append({
                    'annual_rate': rate,
                    'years': years,
                    'max_loan': round(max_loan, 2),
                    'monthly_payment': round(max_monthly_payment, 2)
                })

        return {
            'monthly_income': round(monthly_income, 2),
            'debt_ratio': debt_ratio,
            'max_monthly_payment': round(max_monthly_payment, 2),
            'scenarios': scenarios,
            'currency': 'MAD'
        }

    @staticmethod
    def calculate_roi(initial_investment, annual_return, years, property_value_appreciation=0.03):
        """
        Calculate Return on Investment for real estate

        Args:
            initial_investment: Total initial investment in MAD
            annual_return: Annual rental return (e.g., rental income)
            years: Investment period in years
            property_value_appreciation: Annual property value appreciation rate (default 3%)

        Returns:
            dict with ROI analysis
        """
        total_rental_income = annual_return * years

        # Calculate property value after appreciation
        final_property_value = initial_investment * ((1 + property_value_appreciation) ** years)
        capital_gain = final_property_value - initial_investment

        total_return = total_rental_income + capital_gain
        roi_percentage = (total_return / initial_investment) * 100
        annual_roi = roi_percentage / years

        # Year by year breakdown
        yearly_breakdown = []
        cumulative_return = 0
        property_value = initial_investment

        for year in range(1, years + 1):
            rental_income = annual_return
            property_value *= (1 + property_value_appreciation)
            year_appreciation = property_value - (initial_investment * ((1 + property_value_appreciation) ** (year - 1)))
            cumulative_return += rental_income + year_appreciation

            yearly_breakdown.append({
                'year': year,
                'rental_income': round(rental_income, 2),
                'property_value': round(property_value, 2),
                'appreciation': round(year_appreciation, 2),
                'cumulative_return': round(cumulative_return, 2),
                'cumulative_roi': round((cumulative_return / initial_investment) * 100, 2)
            })

        return {
            'initial_investment': round(initial_investment, 2),
            'annual_rental_return': round(annual_return, 2),
            'investment_period_years': years,
            'total_rental_income': round(total_rental_income, 2),
            'property_value_appreciation_rate': property_value_appreciation,
            'final_property_value': round(final_property_value, 2),
            'capital_gain': round(capital_gain, 2),
            'total_return': round(total_return, 2),
            'roi_percentage': round(roi_percentage, 2),
            'annual_roi': round(annual_roi, 2),
            'yearly_breakdown': yearly_breakdown,
            'currency': 'MAD'
        }

    @staticmethod
    def calculate_construction_cost_estimate(area_m2, quality_level='medium'):
        """
        Estimate construction costs in Morocco based on area and quality

        Args:
            area_m2: Construction area in square meters
            quality_level: 'basic', 'medium', or 'high'

        Returns:
            dict with cost estimate
        """
        # Cost per m2 in MAD (approximate averages for Morocco)
        cost_per_m2 = {
            'basic': 3500,      # Basic finishes
            'medium': 5000,     # Standard finishes
            'high': 7500,       # High-end finishes
            'luxury': 10000     # Luxury finishes
        }

        base_cost_per_m2 = cost_per_m2.get(quality_level, cost_per_m2['medium'])
        base_cost = area_m2 * base_cost_per_m2

        # Additional costs (percentage of base cost)
        architect_fees = base_cost * 0.05  # 5%
        engineer_fees = base_cost * 0.03   # 3%
        permits_fees = area_m2 * 20        # Approximate
        contingency = base_cost * 0.10     # 10% contingency

        total_cost = base_cost + architect_fees + engineer_fees + permits_fees + contingency

        return {
            'area_m2': area_m2,
            'quality_level': quality_level,
            'cost_per_m2': base_cost_per_m2,
            'base_construction_cost': round(base_cost, 2),
            'architect_fees': round(architect_fees, 2),
            'engineer_fees': round(engineer_fees, 2),
            'permits_fees': round(permits_fees, 2),
            'contingency': round(contingency, 2),
            'total_estimated_cost': round(total_cost, 2),
            'currency': 'MAD'
        }
