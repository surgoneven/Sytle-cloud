import json
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class JSONReporter:
    def __init__(self, results: dict):
        self.results = results
        self.timestamp = datetime.utcnow().isoformat()
        logger.info("JSON Reporter initialized")
    
    def write_report(self, filename: str = "scan_results.json"):
        report = {
            "timestamp": self.timestamp,
            "results": self.results
        }
        try:
            with open(filename, "w") as f:
                json.dump(report, f, indent=4)
            logger.info(f"Scan results written to {filename}")
        except Exception as e:
            logger.error(f"Error writing report: {e}")
