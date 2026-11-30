from policyengine_canada.model_api import *
from policyengine_canada.variables.gov.cra.benefits.ccb.child_benefit_reduction import (
    calculate_reduction,
)


class child_benefit(Variable):
    value_type = float
    entity = Household
    label = "Canada child benefit"
    unit = CAD
    documentation = (
        "Non taxable amount paid monthly per children under 18 years of age. "
    )
    definition_period = YEAR

    def formula(household, period, parameters):
        base = household("child_benefit_base", period)
        reduction = household("child_benefit_reduction", period)
        benefit = max_(0, base - reduction)

        eligible = household.members("child_benefit_eligible", period)
        full_custody = household.members("full_custody", period)
        has_shared_custody = household.any(eligible & ~full_custody)
        if not has_shared_custody.any():
            return benefit

        # ITA 122.61(1.1) averages the benefit for all eligible children
        # with the benefit for eligible children in full custody only.
        full_custody_children = eligible & full_custody
        base_person = household.members("child_benefit_base_person", period)
        full_custody_base = household.sum(base_person * full_custody_children)
        income = household("adjusted_family_net_income", period)
        p = parameters(period).gov.cra.benefits.ccb
        full_custody_reduction = calculate_reduction(
            income, household.sum(full_custody_children), p.reduction
        )
        full_custody_benefit = max_(0, full_custody_base - full_custody_reduction)
        return where(
            has_shared_custody, (benefit + full_custody_benefit) / p.divisor, benefit
        )
