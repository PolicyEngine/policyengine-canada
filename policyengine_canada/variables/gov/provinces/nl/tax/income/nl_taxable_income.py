from policyengine_canada.model_api import *


class nl_taxable_income(Variable):
    value_type = float
    entity = Person
    label = "Newfoundland and Labrador taxable income"
    unit = CAD
    definition_period = YEAR
    reference = "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-26000-taxable-income.html"
    defined_for = ProvinceCode.NL
    adds = ["taxable_income"]
