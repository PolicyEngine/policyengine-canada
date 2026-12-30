from policyengine_canada.model_api import *


class taxable_income(Variable):
    value_type = float
    entity = Person
    label = "Federal taxable income (line 26000)"
    unit = CAD
    definition_period = YEAR
    reference = "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-26000-taxable-income.html"

    def formula(person, period, parameters):
        net_income = person("individual_net_income", period)
        deductions = person("deductions_from_net_income", period)
        return max_(0, net_income - deductions)
