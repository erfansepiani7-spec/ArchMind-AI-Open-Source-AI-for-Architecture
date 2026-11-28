
from dataclasses import dataclass


@dataclass
class EnvironmentalData:
    orientation: str
    climate: str
    prevailing_wind: str
    northern_hemisphere: bool = True


def analyze_sunlight(data: EnvironmentalData) -> str:
    orientation = data.orientation.lower()

    recommendations = {
        "north": "Review daylight availability and potential shading.",
        "south": "Study solar exposure and provide suitable shading.",
        "east": "Consider morning sunlight and glare control.",
        "west": "Evaluate afternoon heat gain and shading strategies.",
    }

    return recommendations.get(
        orientation,
        "Study solar exposure on all building facades."
    )


def analyze_wind(data: EnvironmentalData) -> str:
    wind = data.prevailing_wind

    return (
        f"Reported prevailing wind direction: {wind}.\n"
        "Study cross-ventilation opportunities and local wind conditions. "
        "Check nearby buildings and obstructions before deciding on openings."
    )


def analyze_climate(data: EnvironmentalData) -> str:
    strategies = {
        "Hot and Dry": (
            "Consider external shading, thermal mass, "
            "courtyards, and controlled ventilation."
        ),
        "Hot and Humid": (
            "Consider solar shading, moisture-resistant materials, "
            "and effective natural or mechanical ventilation."
        ),
        "Cold": (
            "Prioritize insulation, airtightness, "
            "daylight access, and heat-loss reduction."
        ),
        "Temperate": (
            "Use adaptable shading and ventilation "
            "strategies for seasonal conditions."
        ),
        "Mediterranean": (
            "Consider shaded outdoor spaces, solar control, "
            "and seasonal natural ventilation."
        ),
    }

    return strategies.get(
        data.climate,
        "Study local climate data before selecting environmental strategies."
    )


def generate_environmental_report(
    data: EnvironmentalData
) -> str:
    sunlight = analyze_sunlight(data)
    wind = analyze_wind(data)
    climate = analyze_climate(data)

    return f"""
ARCHMIND AI — ENVIRONMENTAL ANALYSIS
====================================

1. SOLAR ANALYSIS
-----------------
Site Orientation: {data.orientation}

{sunlight}

2. WIND ANALYSIS
----------------
{wind}

3. CLIMATE RESPONSE
------------------
Climate: {data.climate}

{climate}

4. DESIGN DEVELOPMENT
---------------------
- Study seasonal solar paths.
- Review local wind records.
- Consider building orientation.
- Evaluate shading and ventilation.
- Verify environmental assumptions with site data.

IMPORTANT
---------
This is a preliminary conceptual report.
It does not calculate actual solar radiation,
wind speed, or building energy performance.
Professional environmental analysis is required.
"""


if __name__ == "__main__":
    example = EnvironmentalData(
        orientation="South",
        climate="Temperate",
        prevailing_wind="Northwest"
    )

    print(generate_environmental_report(example))
