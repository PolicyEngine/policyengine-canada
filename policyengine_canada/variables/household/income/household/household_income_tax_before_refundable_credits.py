from policyengine_canada.model_api import *


class household_income_tax_before_refundable_credits(Variable):
    value_type = float
    entity = Household
    label = "tax"
    documentation = "Total tax liability before refundable credits."
    unit = CAD
    definition_period = YEAR

    def formula(household, period, parameters):
        taxes = [
            "income_tax_before_refundable_credits",
            "on_income_tax_before_refundable_credits",
            "bc_income_tax_before_refundable_credits",
        ]
        # The New Brunswick tax schedule starts in 2022.
        if period.start.year >= 2022:
            taxes.append("nb_income_tax_before_refundable_credits")
        return add(household, period, taxes)
