
from unittest.mock import call

import pytest

from praktikum.burger import Burger
from burger_test_helpers import make_bun, make_ingredient


class TestBurger:

    def test_burger_is_created_without_bun_and_ingredients(self):
        burger = Burger()

        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns_assigns_bun(self):
        burger = Burger()
        bun = make_bun()

        burger.set_buns(bun)

        assert burger.bun is bun

    def test_add_ingredient_appends_ingredient(self):
        burger = Burger()
        ingredient = make_ingredient()

        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]

    @pytest.mark.parametrize(
        "index, expected_indexes",
        [
            (0, [1, 2]),
            (1, [0, 2]),
            (2, [0, 1]),
        ],
    )
    def test_remove_ingredient_deletes_item_at_index(self, index, expected_indexes):
        burger = Burger()
        ingredients = [make_ingredient(name=f"ingredient {i}") for i in range(3)]
        burger.ingredients = ingredients.copy()

        burger.remove_ingredient(index)

        assert burger.ingredients == [ingredients[i] for i in expected_indexes]

    @pytest.mark.parametrize(
        "old_index, new_index, expected_order",
        [
            (0, 2, ["B", "C", "A"]),
            (2, 0, ["C", "A", "B"]),
            (1, 0, ["B", "A", "C"]),
            (1, 2, ["A", "C", "B"]),
        ],
    )
    def test_move_ingredient_changes_item_position(
        self, old_index, new_index, expected_order
    ):
        burger = Burger()
        burger.ingredients = ["A", "B", "C"]

        burger.move_ingredient(old_index, new_index)

        assert burger.ingredients == expected_order

    @pytest.mark.parametrize(
        "ingredient_prices, expected_price",
        [
            ([], 200),
            ([50], 250),
            ([50, 25], 275),
        ],
    )
    def test_get_price_returns_two_buns_price_plus_ingredients(
        self, ingredient_prices, expected_price
    ):
        burger = Burger()
        bun = make_bun(price=100)
        burger.set_buns(bun)

        ingredients = [make_ingredient(price=price) for price in ingredient_prices]
        for ingredient in ingredients:
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price
        bun.get_price.assert_called_once_with()
        for ingredient in ingredients:
            ingredient.get_price.assert_called_once_with()

    @pytest.mark.parametrize(
        "ingredient_data, expected_receipt",
        [
            (
                [],
                "(==== sesame bun ====)\n"
                "(==== sesame bun ====)\n\n"
                "Price: 200",
            ),
            (
                [("SAUCE", "hot sauce", 50)],
                "(==== sesame bun ====)\n"
                "= sauce hot sauce =\n"
                "(==== sesame bun ====)\n\n"
                "Price: 250",
            ),
            (
                [
                    ("FILLING", "cutlet", 75),
                    ("SAUCE", "chili sauce", 25),
                ],
                "(==== sesame bun ====)\n"
                "= filling cutlet =\n"
                "= sauce chili sauce =\n"
                "(==== sesame bun ====)\n\n"
                "Price: 300",
            ),
        ],
    )
    def test_get_receipt_returns_formatted_receipt(
        self, ingredient_data, expected_receipt
    ):
        burger = Burger()
        bun = make_bun(name="sesame bun", price=100)
        burger.set_buns(bun)

        ingredients = [
            make_ingredient(ingredient_type=kind, name=name, price=price)
            for kind, name, price in ingredient_data
        ]
        for ingredient in ingredients:
            burger.add_ingredient(ingredient)

        assert burger.get_receipt() == expected_receipt
        bun.get_name.assert_has_calls([call(), call()])
        bun.get_price.assert_called_once_with()
        for ingredient in ingredients:
            ingredient.get_type.assert_called_once_with()
            ingredient.get_name.assert_called_once_with()
            ingredient.get_price.assert_called_once_with()
