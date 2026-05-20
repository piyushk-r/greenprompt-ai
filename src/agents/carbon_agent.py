import pandas as pd

from utils.carbon_api import (
    get_carbon_intensity
)

MODEL_POWER_USAGE = {

    "azure/genailab-maas-gpt-4o": 450,

    "azure/genailab-maas-gpt-4o-mini": 150,

    "azure/genailab-maas-gpt-35-turbo": 120,

    "azure_ai/genailab-maas-DeepSeek-R1": 380,

    "azure_ai/genailab-maas-DeepSeek-V3-0324": 320,

    "azure_ai/genailab-maas-Llama-3.3-70B-Instruct": 400,

    "azure_ai/genailab-maas-Llama-3.2-90B-Vision-Instruct": 420,

    "azure_ai/genailab-maas-Llama-4-Maverick-17B-128E-Instruct-FP8": 350,

    "azure_ai/genailab-maas-Phi-4-reasoning": 180,

    "azure_ai/genailab-maas-Phi-3.5-vision-instruct": 200
}

class CarbonAgent:

    def analyze(
        self,
        model,
        tokens,
        region
    ):

        carbon_intensity = (
            get_carbon_intensity(region)
        )

        gpu_power = MODEL_POWER_USAGE.get(
            model,
            250
        )

        estimated_kwh = (
            gpu_power
            * tokens
        ) / 1000000

        carbon = (
            estimated_kwh
            * carbon_intensity
        )

        carbon = round(carbon, 4)

        if carbon < 5:

            level = "🟢 Low"

        elif carbon < 20:

            level = "🟡 Moderate"

        else:

            level = "🔴 High"

        return {

            "carbon": carbon,

            "gpu_power": gpu_power,

            "carbon_intensity":
            carbon_intensity,

            "level": level
        }