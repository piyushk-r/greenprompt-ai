import requests
import os

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv(
    "ELECTRICITYMAP_API_KEY"
)

REGION_MAP = {

    "India": "IN",

    "US": "US-CAL-CISO",

    "EU": "FR",

    "Nordics": "SE"
}

def get_carbon_intensity(region):

    zone = REGION_MAP.get(
        region,
        "IN"
    )

    url = (
        "https://api.electricitymap.org"
        f"/v3/carbon-intensity/latest?zone={zone}"
    )

    headers = {

        "auth-token": API_KEY
    }

    try:

        response = requests.get(
            url,
            headers=headers
        )

        data = response.json()

        return data.get(
            "carbonIntensity",
            500
        )

    except:

        return 500