import os
from datetime import datetime


def capture_screenshot(
        driver,
        test_name):

    os.makedirs(
        "reports/screenshots",
        exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        f"reports/screenshots/"
        f"{test_name}_{timestamp}.png"
    )

    driver.save_screenshot(
        filename
    )

    return filename