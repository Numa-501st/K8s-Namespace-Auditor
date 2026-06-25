import json

from datetime import datetime


def generate_json_report(
    data,
    filename
):

    report = {

        "generated_at": datetime.now().isoformat(),

        "results": data

    }

    with open(
        filename,
        "w"
    ) as f:

        json.dump(
            report,
            f,
            indent=4
        )

    print(
        "Report generated and saved to reports directory"
    )