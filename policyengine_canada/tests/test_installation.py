"""Run after installing Canada with minimum and current PolicyEngine Core."""

from importlib.metadata import requires, version

from packaging.requirements import Requirement

import policyengine_canada


def test_core_supplies_shared_dependencies():
    shared = {"h5py", "numexpr", "pytest", "sortedcontainers"}
    canada = {Requirement(item).name for item in requires("policyengine-canada")}
    assert canada.isdisjoint(shared)

    core = {
        req.name: req
        for req in map(Requirement, requires("policyengine-core"))
        if req.marker is None or req.marker.evaluate()
    }
    for name in shared:
        assert version(name) in core[name].specifier
