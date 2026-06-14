from src.analytics import generate_metrics


def generate_report():

    metrics = generate_metrics()

    if metrics is None:
        return

    with open(
        "outputs/reports/daily_report.txt",
        "w"
    ) as file:

        file.write(
            "SMART AGRICULTURE REPORT\n\n"
        )

        for key, value in metrics.items():

            file.write(
                f"{key}: {value}\n"
            )

    print(
        "Report Generated Successfully"
    )