import unittest


def calculate_yoy_change(spending_data):
    sorted_years = sorted(spending_data.keys())
    changes = {}

    for i in range(1, len(sorted_years)):
        current_year = sorted_years[i]
        previous_year = sorted_years[i - 1]
        current_spending = spending_data[current_year]
        previous_spending = spending_data[previous_year]

        if previous_spending == 0:
            changes[current_year] = None
            continue

        spending_diff = current_spending - previous_spending
        change = (spending_diff / previous_spending) * 100

        if current_spending > previous_spending:
            change = abs(change)

        changes[current_year] = change

    return changes


# calculate_yoy_change({2020: 1000, 2021: 1200, 2022: 1300, 2023: 1600})


class TestCalculateYoYChange(unittest.TestCase):
    def test_yoy_positive_increase(self):
        spending_data = {2020: 1000, 2021: 1200, 2022: 1300, 2023: 1600}
        expected = {2021: 20.0, 2022: 8.333333333333332, 2023: 23.076923076923077}

        self.assertEqual(calculate_yoy_change(spending_data), expected)

    def test_yoy_with_zero_previous(self):
        spending_data = {2020: 0, 2021: 500}
        expected = {2021: None}

        self.assertEqual(calculate_yoy_change(spending_data), expected)

    def test_yoy_negative_spending(self):
        spending_data = {2020: 1000, 2021: 1200, 2022: -100, 2023: 1600}
        expected = {2021: 20.0, 2022: -108.33333333333333, 2023: 1700.0}

        self.assertEqual(calculate_yoy_change(spending_data), expected)


unittest.TextTestRunner().run(unittest.makeSuite(TestCalculateYoYChange))
