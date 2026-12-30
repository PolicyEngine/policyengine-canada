from policyengine_canada.model_api import *


class qc_fa_school_supplies_amount(Variable):
    value_type = float
    entity = Person
    label = "Quebec family allowance school supplies amount before custody adjustment"
    reference = "https://www.rrq.gouv.qc.ca/en/enfants/Pages/supplement-achat-fournitures-scolaires.aspx"
    definition_period = YEAR
    defined_for = ProvinceCode.QC

    def formula(person, period, parameters):
        p = parameters(period).gov.provinces.qc.tax.income.credits.fa.supplement
        age = person("age", period)
        return where(
            person("is_disabled", period),
            p.school_supplies.handicapped_child.calc(age),
            p.school_supplies.non_handicapped_child.calc(age),
        )
