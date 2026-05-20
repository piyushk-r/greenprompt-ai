import json
import os

LOG_FILE = "data/logs/usage_logs.json"

def save_log(
    prompt,
    response,
    model,
    tokens,
    carbon,
    latency,
    region
):

    os.makedirs(
        "data/logs",
        exist_ok=True
    )

    log_data = {

        "prompt": prompt,

        "response": response,

        "model": model,

        "tokens": tokens,

        "carbon": carbon,

        "latency": latency,

        "region": region
    }

    if os.path.exists(LOG_FILE):

        with open(
            LOG_FILE,
            "r"
        ) as f:

            try:

                data = json.load(f)

            except:

                data = []

    else:

        data = []

    data.append(log_data)

    with open(
        LOG_FILE,
        "w"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )