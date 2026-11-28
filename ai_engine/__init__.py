
import os

from huggingface_hub import InferenceClient


DEFAULT_MODEL = "deepseek-ai/DeepSeek-V3-0324"

SYSTEM_PROMPT = """
You are ArchMind AI, an architectural design assistant.

Your responsibilities:
- Help users explore architectural concepts.
- Explain spatial planning principles.
- Suggest design strategies based on user requirements.
- Discuss site analysis, orientation, daylight, and climate.
- Help organize architectural briefs and space programs.
- Respond clearly and professionally.

Rules:
- Respond in the same language as the user.
- Be precise and explain assumptions.
- Never invent site measurements, weather data, regulations, or survey results.
- Clearly distinguish conceptual suggestions from verified technical analysis.
- Do not claim to have inspected drawings, maps, or images unless they were provided.
- Do not replace licensed architects, engineers, or local building authorities.
- For structural, fire safety, accessibility, and code compliance questions,
  recommend verification by qualified professionals.
"""


class ArchitectureAssistantError(Exception):
    """Raised when the architecture assistant cannot complete a request."""


def generate_response(messages, max_tokens=900):
    """
    Generate an architectural response using Hugging Face Inference Providers.

    messages format:
    [
        {"role": "user", "content": "Your question"}
    ]
    """

    token = os.environ.get("HF_TOKEN")

    if not token:
        raise ArchitectureAssistantError(
            "AI service is not configured. Add HF_TOKEN to Streamlit Secrets."
        )

    if not messages:
        raise ArchitectureAssistantError(
            "Please enter a message before requesting an AI response."
        )

    model = os.environ.get("HF_MODEL", DEFAULT_MODEL)

    try:
        client = InferenceClient(
            token=token,
            provider="auto",
        )

        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                *messages,
            ],
            max_tokens=max_tokens,
            temperature=0.5,
        )

        answer = response.choices[0].message.content

        if not answer:
            raise ArchitectureAssistantError(
                "The AI model returned an empty response."
            )

        return answer.strip()

    except ArchitectureAssistantError:
        raise

    except Exception as error:
        raise ArchitectureAssistantError(
            "AI request failed. Check your Hugging Face token, "
            "model availability, provider access, and usage limits. "
            f"Technical details: {error}"
        ) from error
