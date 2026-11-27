
import unittest

from tools.architecture_prompt_builder import (
    generate_architecture_prompt
)


class TestArchitecturePromptBuilder(unittest.TestCase):

    def test_prompt_contains_project_details(self):
        result = generate_architecture_prompt(
            project_type="Residential Building",
            architectural_style="Contemporary",
            location="Urban Environment",
            main_materials="Concrete, Glass",
            design_goals="Sustainable design"
        )

        self.assertIn("Residential Building", result)
        self.assertIn("Contemporary", result)
        self.assertIn("Sustainable design", result)

    def test_prompt_is_not_empty(self):
        result = generate_architecture_prompt(
            "House",
            "Modern",
            "Urban",
            "Concrete",
            "Functional design"
        )

        self.assertTrue(result.strip())


if __name__ == "__main__":
    unittest.main()
