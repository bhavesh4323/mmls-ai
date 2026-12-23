"""Shared role-based inventory visibility helpers."""


_ECHELON_ALIASES = {
    "r1": "Role1",
    "role1": "Role1",
    "r2": "Role2",
    "r2e": "Role2",
    "role2": "Role2",
    "role2e": "Role2",
    "r3": "Role3",
    "role3": "Role3",
}


def normalize_echelon(value):
    normalized = "".join(char for char in str(value or "").casefold() if char.isalnum())
    return _ECHELON_ALIASES.get(normalized)


def filter_visible_items(items, assigned_echelon, view_all=False):
    if view_all:
        return list(items)

    assigned = normalize_echelon(assigned_echelon)
    if assigned is None:
        return []

    return [
        item for item in items
        if isinstance(item, dict) and normalize_echelon(item.get("echelon")) == assigned
    ]
