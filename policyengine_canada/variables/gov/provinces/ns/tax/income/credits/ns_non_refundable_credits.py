from policyengine_canada.model_api import *


class ns_non_refundable_credits(Variable):
    value_type = float
    entity = Person
    label = "Nova Scotia non-refundable tax credits"
    defined_for = ProvinceCode.NS
    unit = CAD
    definition_period = YEAR

    def formula_2022(person, period, parameters):
        p = parameters(period).gov.provinces.ns.tax.income
        amounts = add(person, period, p.credits.non_refundable)
        # The age tax credit is already expressed in tax dollars.
        return amounts * p.rate.rates[0] + person("ns_age_tax_credit", period)
