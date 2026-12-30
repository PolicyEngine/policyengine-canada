from policyengine_canada.model_api import *


class cwb_eligible_spouse(Variable):
    value_type = bool
    entity = Person
    label = "Eligible spouse for the Canada workers benefit"
    definition_period = YEAR
    reference = "https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-s6/5000-s6-25e.pdf"

    def formula(person, period, parameters):
        # Enter eligibility directly for Schedule 6 exclusions such as
        # non-residence or full-time study exceeding the 13-week limit.
        return person("is_spouse", period) & person.household("is_married", period)
