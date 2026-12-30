from policyengine_canada.model_api import *


class income_tax_before_credits(Variable):
    value_type = float
    entity = Person
    label = "Income tax before non-refundable tax credits"
    unit = CAD
    documentation = "Federal income tax before non-refundable credits."
    definition_period = YEAR

    def formula(person, period, parameters):
        income = person("individual_net_income", period)
        gov = parameters(period).gov.cra.tax.income
        return gov.income_tax_schedule.calc(income)
