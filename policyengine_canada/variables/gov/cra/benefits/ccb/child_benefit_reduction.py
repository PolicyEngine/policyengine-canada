from policyengine_canada.model_api import *


class child_benefit_reduction(Variable):
    value_type = float
    entity = Household
    label = "Canada Child Benefit reduction"
    unit = CAD
    documentation = (
        "Non taxable amount paid monthly per children under 18 years of age. "
    )
    definition_period = YEAR

    def formula(household, period, parameters):
        income = household("adjusted_family_net_income", period)
        children = household("child_benefit_eligible_children", period)
        p = parameters(period).gov.cra.benefits.ccb.reduction
        fixed = p.upper_band_fixed
        amount = fixed.calc(children) if fixed.amounts else None

        def reduction(schedule):
            # Earlier schedules have no published fixed amount in the model.
            if amount is None:
                return schedule.calc(income)
            excess = income - schedule.thresholds[-1]
            return where(
                excess > 0,
                amount + schedule.rates[-1] * excess,
                schedule.calc(income),
            )

        return select(
            # Conditions.
            [children == 1, children == 2, children == 3, children > 3],
            # Results.
            [
                reduction(p.one_child),
                reduction(p.two_children),
                reduction(p.three_children),
                reduction(p.four_or_more_children),
            ],
            default=0,
        )
