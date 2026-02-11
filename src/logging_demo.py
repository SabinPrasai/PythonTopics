import logging

logging.basicConfig(
    level = logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

logging.debug("Pipeline Started")
logging.info("Pipeline Started")
logging.warning("Pipeline Started")
logging.error("Pipeline Started")
logging.critical("Pipeline Started")

try:
    amount = "100"
    total = amount + 50
    logging.info(f"This amount calculated : {total}")
except Exception as e:
    logging.error (f"pipeline failed : {e}")

logging.info("Pipeline finished")