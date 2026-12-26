import logging
from pathlib import Path


def configure_logging(root_dir):

    log_dir = Path(root_dir) / "logs"

    log_dir.mkdir(parents=True, exist_ok=True)

    log_file = log_dir / "application.log"

    logging.basicConfig(
        level=logging.INFO,
        format=("%(asctime)s | %(levelname)s | %(name)s | %(message)s"),
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )

    return logging.getLogger("UAD")
