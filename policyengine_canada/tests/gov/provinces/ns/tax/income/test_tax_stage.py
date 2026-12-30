from policyengine_canada import system


def test_ns_gross_tax_label():
    tax = system.get_variable("ns_income_tax_before_non_refundable_credits")
    assert tax.label == "Nova Scotia income tax before non-refundable credits"
