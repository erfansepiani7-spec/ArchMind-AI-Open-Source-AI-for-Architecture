
def generate_architecture_prompt(
    project_type,
    architectural_style,
    location,
    main_materials,
    design_goals
):
    prompt = f"""
You are an architectural design assistant.

PROJECT TYPE:
{project_type}

ARCHITECTURAL STYLE:
{architectural_style}

LOCATION:
{location}

MAIN MATERIALS:
{main_materials}

DESIGN GOALS:
{design_goals}

Generate a detailed architectural concept including:
1. Design concept
2. Spatial organization
3. Material strategy
4. Environmental considerations
5. Architectural visualization description

Focus on creativity, functionality,
context, and architectural coherence.
"""
    return prompt.strip()


if __name__ == "__main__":
    result = generate_architecture_prompt(
        project_type="Residential Building",
        architectural_style="Contemporary",
        location="Urban Environment",
        main_materials="Concrete, Glass, Wood",
        design_goals="Sustainable and functional design"
    )

    print(result)
