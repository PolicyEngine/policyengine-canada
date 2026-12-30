from policyengine_canada.model_api import *


class ns_income_tax_before_refundable_credits(Variable):
    value_type = float
    entity = Person
    label = "Nova Scotia income tax before refundable credits"
    unit = CAD
    definition_period = YEAR
    reference = "https://www.canada.ca/en/revenue-agency/services/tax/individuals/frequently-asked-questions-individuals/canadian-income-tax-rates-individuals-current-previous-years.html"
    defined_for = ProvinceCode.NS

    def formula(person, period, parameters):
        gross = person("ns_income_tax_before_non_refundable_credits", period)
        credits = person("ns_non_refundable_credits", period)
        return max_(gross - credits, 0)
