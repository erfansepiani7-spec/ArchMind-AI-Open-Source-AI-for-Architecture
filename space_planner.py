
from dataclasses import dataclass


@dataclass
class Space:
    name: str
    area: float
    quantity: int
    category: str


def calculate_space_program(spaces):
    if not spaces:
        raise ValueError("At least one space is required.")

    results = []
    total_area = 0

    for space in spaces:
        if space.area <= 0 or space.quantity <= 0:
            raise ValueError(
                "Space area and quantity must be positive."
            )

        subtotal = space.area * space.quantity
        total_area += subtotal

        results.append({
            "name": space.name,
            "category": space.category,
            "unit_area": space.area,
            "quantity": space.quantity,
            "total_area": subtotal
        })

    return results, total_area


def generate_space_report(spaces):
    results, total_area = calculate_space_program(spaces)

    report = """
ARCHMIND AI — ARCHITECTURAL SPACE PROGRAM
=========================================
"""

    for index, item in enumerate(results, start=1):
        report += f"""
{index}. {item['name']}
Category: {item['category']}
Unit Area: {item['unit_area']:.2f} m²
Quantity: {item['quantity']}
Total Area: {item['total_area']:.2f} m²
"""

    report += f"""
-----------------------------------------
TOTAL PROGRAM AREA: {total_area:.2f} m²

IMPORTANT
---------
This is a preliminary space program.
It does not include all circulation, structural,
service, or regulatory requirements.
Verify areas against the project brief
and applicable local building regulations.
"""

    return report, results, total_area


if __name__ == "__main__":
    example_spaces = [
        Space("Living Room", 30, 1, "Living"),
        Space("Bedroom", 16, 3, "Private"),
        Space("Kitchen", 14, 1, "Service"),
        Space("Bathroom", 6, 2, "Service"),
    ]

    report, results, total = generate_space_report(
        example_spaces
    )

    print(report)
