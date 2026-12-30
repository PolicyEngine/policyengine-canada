from policyengine_canada.model_api import *


class benefits(Variable):
    value_type = float
    entity = Household
    label = "benefits"
    unit = CAD
    definition_period = YEAR
    adds = [
        "child_benefit",
        "child_disability_benefit",
        "canada_workers_benefit",
        "dental_benefit",
        "oas_net",
        # Alberta programs.
        "ab_benefits",
        # Nova Scotia programs.
        "ns_benefits",
        # Nunavut programs.
        "nu_benefits",
        # Ontario programs.
        "on_benefits",
        # British Columbia programs.
        "bc_benefits",
        # New Brunswick programs.
        "nb_benefits",
        # Saskatchewan programs.
        "sk_benefits",
        # Yukon programs.
        "yt_child_benefit",
        "yt_government_carbon_price_rebate",
    ]
