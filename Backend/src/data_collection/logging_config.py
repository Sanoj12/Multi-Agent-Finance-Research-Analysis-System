
import logging


def set_logging():

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filename="finance_project.log",
        encoding="utf-8"
    )

    logger = logging.getLogger("FinanceResearch")

    return logger


logger = set_logging()
