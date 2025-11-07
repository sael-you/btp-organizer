"""
Moroccan tax calculation utilities for construction projects
"""

class MoroccanTaxCalculator:
    """Calculator for Moroccan taxes related to construction"""

    # VAT Rates (TVA - Taxe sur la Valeur Ajoutée)
    VAT_STANDARD = 0.20  # 20% standard rate
    VAT_CONSTRUCTION_MATERIALS = 0.14  # 14% for construction materials
    VAT_REDUCED = 0.07  # 7% for essential products
    VAT_EXEMPT = 0.00  # Exempt categories

    # Registration fees (Droits d'enregistrement)
    REGISTRATION_FEE_RATE = 0.025  # 2.5% for property registration

    # Conservation fees (Conservation foncière)
    CONSERVATION_FEE_RATE = 0.01  # 1% for land registry

    @staticmethod
    def calculate_vat(amount, vat_rate=VAT_STANDARD):
        """
        Calculate VAT amount

        Args:
            amount: Base amount in MAD
            vat_rate: VAT rate (default 20%)

        Returns:
            dict with base_amount, vat_amount, and total_with_vat
        """
        vat_amount = amount * vat_rate
        total = amount + vat_amount

        return {
            'base_amount': round(amount, 2),
            'vat_rate': vat_rate,
            'vat_amount': round(vat_amount, 2),
            'total_with_vat': round(total, 2)
        }

    @staticmethod
    def calculate_land_acquisition_fees(land_price):
        """
        Calculate all fees related to land acquisition in Morocco

        Args:
            land_price: Purchase price of land in MAD

        Returns:
            dict with breakdown of all fees
        """
        registration_fee = land_price * MoroccanTaxCalculator.REGISTRATION_FEE_RATE
        conservation_fee = land_price * MoroccanTaxCalculator.CONSERVATION_FEE_RATE

        # Notary fees (approximate, varies by notary)
        if land_price <= 100000:
            notary_fee = land_price * 0.02  # 2%
        elif land_price <= 500000:
            notary_fee = 2000 + (land_price - 100000) * 0.015  # 1.5%
        else:
            notary_fee = 8000 + (land_price - 500000) * 0.01  # 1%

        total_fees = registration_fee + conservation_fee + notary_fee
        total_cost = land_price + total_fees

        return {
            'land_price': round(land_price, 2),
            'registration_fee': round(registration_fee, 2),
            'conservation_fee': round(conservation_fee, 2),
            'notary_fee': round(notary_fee, 2),
            'total_fees': round(total_fees, 2),
            'total_cost': round(total_cost, 2),
            'currency': 'MAD'
        }

    @staticmethod
    def calculate_construction_permit_fees(construction_area_m2, zone_type='urban'):
        """
        Calculate construction permit fees (Taxe sur les opérations de construction)

        Args:
            construction_area_m2: Construction area in square meters
            zone_type: 'urban' or 'rural'

        Returns:
            dict with permit fees breakdown
        """
        # Base rate per m2 (varies by municipality, this is an average)
        if zone_type == 'urban':
            rate_per_m2 = 20  # MAD per m2 for urban zones
        else:
            rate_per_m2 = 10  # MAD per m2 for rural zones

        permit_fee = construction_area_m2 * rate_per_m2

        # Administrative fees (fixed)
        administrative_fee = 500

        total = permit_fee + administrative_fee

        return {
            'construction_area_m2': construction_area_m2,
            'zone_type': zone_type,
            'rate_per_m2': rate_per_m2,
            'permit_fee': round(permit_fee, 2),
            'administrative_fee': administrative_fee,
            'total_permit_cost': round(total, 2),
            'currency': 'MAD'
        }

    @staticmethod
    def get_vat_category(expense_category):
        """
        Get the appropriate VAT rate for a given expense category

        Args:
            expense_category: Category of expense

        Returns:
            float: VAT rate to apply
        """
        vat_rates = {
            'materials': MoroccanTaxCalculator.VAT_CONSTRUCTION_MATERIALS,
            'land': MoroccanTaxCalculator.VAT_EXEMPT,
            'permits': MoroccanTaxCalculator.VAT_EXEMPT,
            'labor': MoroccanTaxCalculator.VAT_STANDARD,
            'equipment': MoroccanTaxCalculator.VAT_STANDARD,
            'other': MoroccanTaxCalculator.VAT_STANDARD
        }

        return vat_rates.get(expense_category, MoroccanTaxCalculator.VAT_STANDARD)
