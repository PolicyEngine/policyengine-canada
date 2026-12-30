from pathlib import Path

import yaml


def has_metadata_name(node):
    if isinstance(node, dict):
        metadata = node.get("metadata")
        if isinstance(metadata, dict) and "name" in metadata:
            return True
        return any(has_metadata_name(value) for value in node.values())
    if isinstance(node, list):
        return any(has_metadata_name(item) for item in node)
    return False


def test_parameters_without_metadata_name():
    root = Path(__file__).parents[1] / "parameters"
    paths = sorted(root.rglob("*.yaml"))
    assert paths
    offenders = []
    for path in paths:
        # Keep scalar keys such as year-zero dates as strings.
        data = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        if has_metadata_name(data):
            offenders.append(str(path.relative_to(root)))
    assert not offenders, (
        f"{len(offenders)} of {len(paths)} files have metadata.name: {offenders}"
    )
