from policyengine_canada.model_api import *


class ns_income_assistance_exempt_property(Variable):
    value_type = float
    entity = Household
    label = "Nova Scotia Income Assistance exempt property"
    documentation = (
        "Section 25 exemptions included in real_and_personal_property, such as "
        "equity in a qualifying home or a vehicle used for basic transportation. "
        "Exclude amounts reported as exempt liquid assets."
    )
    unit = CAD
    definition_period = YEAR
    reference = "https://novascotia.ca/just/regulations/regs/esiaregs.htm#TOC3_25"
    defined_for = ProvinceCode.NS
