from policyengine_canada.model_api import *


class ns_income_assistance_countable_property(Variable):
    value_type = float
    entity = Household
    label = "Nova Scotia Income Assistance countable property"
    unit = CAD
    definition_period = YEAR
    reference = "https://novascotia.ca/just/regulations/regs/esiaregs.htm#TOC3_25"
    defined_for = ProvinceCode.NS

    def formula(household, period, parameters):
        gross = household("real_and_personal_property", period)
        exempt = household("ns_income_assistance_exempt_property", period)
        return max_(gross - max_(exempt, 0), 0)
