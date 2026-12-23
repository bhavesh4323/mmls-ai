import unittest

from role_access import filter_visible_items, normalize_echelon


class RoleAccessTests(unittest.TestCase):
    def setUp(self):
        self.items = [
            {"item_id": "R1-ITEM", "echelon": "Role1"},
            {"item_id": "R2-ITEM", "echelon": "Role 2"},
            {"item_id": "R2E-ITEM", "echelon": "R2E"},
            {"item_id": "R3-ITEM", "echelon": "Role3"},
        ]

    def test_role_one_only_sees_role_one_inventory(self):
        visible = filter_visible_items(self.items, "Role1")
        self.assertEqual([item["item_id"] for item in visible], ["R1-ITEM"])

    def test_role_two_includes_role_two_echelon_aliases(self):
        visible = filter_visible_items(self.items, "R2")
        self.assertEqual(
            [item["item_id"] for item in visible],
            ["R2-ITEM", "R2E-ITEM"],
        )

    def test_role_three_can_view_all_echelons(self):
        visible = filter_visible_items(self.items, "Role3", view_all=True)
        self.assertEqual(visible, self.items)

    def test_unknown_echelon_has_no_visible_items(self):
        self.assertEqual(filter_visible_items(self.items, "unknown"), [])
        self.assertEqual(normalize_echelon(" Role 2 "), "Role2")


if __name__ == "__main__":
    unittest.main()
