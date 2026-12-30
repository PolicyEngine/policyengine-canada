from policyengine_canada.model_api import *


class nb_income_tax_before_refundable_credits(Variable):
    value_type = float
    entity = Person
    label = "New Brunswick income tax before refundable credits"
    unit = CAD
    definition_period = YEAR
    reference = "https://www.canada.ca/en/revenue-agency/services/tax/individuals/frequently-asked-questions-individuals/canadian-income-tax-rates-individuals-current-previous-years.html"
    defined_for = ProvinceCode.NB

    def formula(person, period, parameters):
        tax = person("nb_income_tax_before_credits", period)
        if period.start.year < 2022:
            return tax

        reduction = person.household("nb_low_income_tax_reduction", period)
        # Use the head as the claimant, or the sole member in a single return.
        head = person("is_head", period) | (person.household.nb_persons() == 1)
        # NB428 lines 86–88 transfer only the unused balance to the spouse.
        head_tax = person.household.sum(head * tax)
        unused = max_(0, reduction - head_tax)
        claim = where(head, reduction, person("is_spouse", period) * unused)
        return max_(0, tax - claim)
