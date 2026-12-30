from policyengine_canada.model_api import *


class total_individual_pre_tax_income(Variable):
    value_type = float
    entity = Person
    label = "Total Individual Pre Tax Income"
    unit = CAD
    documentation = (
        "Sum of individual income before deductions. Exclude separately reported "
        "RDSP and other taxable income from pension and savings plan income "
        "and other aggregate inputs."
    )
    definition_period = YEAR
    reference = "https://www.canada.ca/en/financial-consumer-agency/services/financial-toolkit/taxes/taxes-2/4.html"

    adds = [
        "benefits_income",
        "employment_income",
        "investment_income",
        "other_taxable_income",
        "pension_and_savings_plan_income",
        "registered_disability_savings_plan_income",
        "self_employment_income",
    ]
