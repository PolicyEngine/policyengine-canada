from policyengine_canada.model_api import *


class deductions_from_net_income(Variable):
    value_type = float
    entity = Person
    label = "Deductions from net income (line 25700)"
    unit = CAD
    definition_period = YEAR
    reference = "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-26000-taxable-income.html"

    adds = ["canadian_armed_forces_and_personnel_deduction"]
