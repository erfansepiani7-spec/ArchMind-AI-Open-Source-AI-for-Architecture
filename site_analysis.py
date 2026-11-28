
from dataclasses import dataclass


@dataclass
class SiteData:
    location: str
    area: float
    length: float
    width: float
    orientation: str
    road_access: str
    climate: str
    slope: str
    surroundings: str


def analyze_site(site: SiteData) -> str:
    """Generate a preliminary architectural site analysis report."""

    if site.area <= 0 or site.length <= 0 or site.width <= 0:
        raise ValueError("Area, length, and width must be positive.")

    if site.length * site.width > site.area * 1.5:
        raise ValueError(
            "Check the dimensions: length × width is inconsistent with site area."
        )

    report = f"""
ARCHMIND AI — SITE ANALYSIS REPORT
==================================

1. SITE INFORMATION
-------------------
Location: {site.location}
Site Area: {site.area:.2f} square meters
Length: {site.length:.2f} meters
Width: {site.width:.2f} meters

2. SITE ORIENTATION
-------------------
Orientation: {site.orientation}

Design consideration:
Consider solar exposure, daylight availability,
and building orientation during early design development.

3. ACCESSIBILITY
----------------
Road Access: {site.road_access}

Design consideration:
Study pedestrian and vehicle access separately.
Consider safe entrances and service circulation.

4. CLIMATE
----------
Climate: {site.climate}

Design consideration:
Consider shading, natural ventilation,
insulation, and suitable building materials.

5. TOPOGRAPHY
-------------
Slope: {site.slope}

Design consideration:
Review drainage, accessibility,
and foundation requirements with a qualified professional.

6. SURROUNDING CONTEXT
----------------------
{site.surroundings}

Design consideration:
Study neighboring buildings, privacy,
noise, views, and urban context.

7. PRELIMINARY DESIGN RECOMMENDATIONS
------------------------------------
- Study the relationship between the building and site boundaries.
- Identify suitable locations for entrances.
- Consider daylight and natural ventilation.
- Review local planning and zoning regulations.
- Develop alternative building massing concepts.

IMPORTANT DISCLAIMER
--------------------
This report is an early conceptual assessment.
It is not a verified engineering survey, environmental study,
or confirmation of building-code compliance.
Professional site investigation is required.
"""

    return report


if __name__ == "__main__":
    example = SiteData(
        location="Example Site",
        area=600,
        length=30,
        width=20,
        orientation="South",
        road_access="North side",
        climate="Temperate",
        slope="Nearly flat",
        surroundings="Residential buildings",
    )

    print(analyze_site(example))
