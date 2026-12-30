from policyengine_canada.model_api import *


class qc_fa_is_school_age(Variable):
    value_type = bool
    entity = Person
    label = "Meets the school age rule for Quebec family allowance school supplies"
    reference = "https://www.rrq.gouv.qc.ca/en/enfants/Pages/supplement-achat-fournitures-scolaires.aspx"
    definition_period = YEAR
    defined_for = ProvinceCode.QC

    def formula(person, period, parameters):
        return person("qc_fa_school_supplies_amount", period) > 0
