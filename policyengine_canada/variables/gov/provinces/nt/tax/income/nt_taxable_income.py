from policyengine_canada.model_api import *


class nt_taxable_income(Variable):
    value_type = float
    entity = Person
    label = "Northwest Territories taxable income"
    unit = CAD
    definition_period = YEAR
    reference = "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-26000-taxable-income.html"
    defined_for = ProvinceCode.NT
    adds = ["taxable_income"]
