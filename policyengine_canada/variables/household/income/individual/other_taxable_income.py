from policyengine_canada.model_api import *


class other_taxable_income(Variable):
    value_type = float
    entity = Person
    label = "Other taxable income"
    unit = CAD
    documentation = (
        "Taxable amounts from line 13000 not already included in another income "
        "input, such as pension and savings plan income. Enter RDSP income "
        "(line 12500) separately as registered_disability_savings_plan_income."
    )
    definition_period = YEAR
