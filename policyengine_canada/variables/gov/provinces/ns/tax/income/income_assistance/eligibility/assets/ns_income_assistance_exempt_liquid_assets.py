from policyengine_canada.model_api import *


class ns_income_assistance_exempt_liquid_assets(Variable):
    value_type = float
    entity = Household
    label = "Nova Scotia Income Assistance exempt liquid assets"
    documentation = (
        "Section 25 exemptions included in household_liquid_assets, such as "
        "the qualifying portion of an employment pension RRSP. "
        "Exclude amounts reported as exempt property."
    )
    unit = CAD
    definition_period = YEAR
    reference = "https://novascotia.ca/just/regulations/regs/esiaregs.htm#TOC3_25"
    defined_for = ProvinceCode.NS
