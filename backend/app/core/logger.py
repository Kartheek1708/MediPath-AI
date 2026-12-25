import logging 

# Create MediPath AI logger 
logger = logging.getLogger("medipath")

# Set logging level
logger.setLevel(logging.INFO)

# Create a console handler
handler = logging.StreamHandler()

# Set log message format
formatter = logging.Formatter(
    "%(asctime)s - $(name)s - %(levelname)s - %(message)s"
)
handler.setFormatter(formatter)

# Add handler to logger
if not logger.handlers:
    logger.addHandler(handler)

# Avoid duplicate log messages
logger.propagate = False    