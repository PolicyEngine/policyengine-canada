from policyengine_canada.model_api import *


class cwb_secondary_earner_exemption(Variable):
    value_type = float
    entity = Household
    label = "Canada workers benefit secondary earner exemption"
    definition_period = YEAR
    unit = CAD
    reference = "https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-s6/5000-s6-25e.pdf"

    def formula_2025(household, period, parameters):
        person = household.members
        head = person("is_head", period)
        spouse = person("cwb_eligible_spouse", period)
        working = person("working_income", period)
        head_income = household.sum(head * working)
        spouse_income = household.sum(spouse * working)

        # Schedule 6, Part B, line 14 uses the spouse's column on a tie.
        adjusted = max_(
            0,
            person("individual_net_income", period)
            - person("universal_child_care_benefit", period)
            - person("registered_disability_savings_plan_income", period),
        )
        secondary_adjusted = where(
            head_income < spouse_income,
            household.sum(head * adjusted),
            household.sum(spouse * adjusted),
        )
        limit = parameters(period).gov.cra.benefits.cwb.secondary_earner_exemption
        secondary_working = max_(0, min_(head_income, spouse_income))
        return min_(secondary_working, min_(secondary_adjusted, limit))
