from policyengine_canada.model_api import *


class ns_income_assistance_countable_liquid_assets(Variable):
    value_type = float
    entity = Household
    label = "Nova Scotia Income Assistance countable liquid assets"
    unit = CAD
    definition_period = YEAR
    reference = "https://novascotia.ca/just/regulations/regs/esiaregs.htm#TOC3_25"
    defined_for = ProvinceCode.NS

    def formula(household, period, parameters):
        gross = household("household_liquid_assets", period)
        exempt = household("ns_income_assistance_exempt_liquid_assets", period)
        return max_(gross - max_(exempt, 0), 0)
