from policyengine_canada.model_api import *


class cwb_adjusted_family_net_income(Variable):
    value_type = float
    entity = Household
    label = "Adjusted family net income after the CWB secondary earner exemption"
    definition_period = YEAR
    unit = CAD
    reference = "https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-s6/5000-s6-25e.pdf"

    adds = ["adjusted_family_net_income"]
    subtracts = ["cwb_secondary_earner_exemption"]
