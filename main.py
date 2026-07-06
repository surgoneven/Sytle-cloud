import argparse
import logging
from scanners.aws_s3 import AWSS3Scanner
from reporters.json_reporter import JSONReporter

logger = logging.getLogger(__name__)

def setup_logging(level=logging.INFO):
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[logging.StreamHandler()]
    )

def main():
    setup_logging()
    
    parser = argparse.ArgumentParser(description="Cloud Security Scanner")
    parser.add_argument("--provider", required=True, choices=["aws"])
    parser.add_argument("--region", default="us-east-1")
    args = parser.parse_args()
    
    if args.provider == "aws":
        scanner = AWSS3Scanner(region=args.region)
    else:
        logger.error(f"Unsupported provider: {args.provider}")
        exit(1)
    
    try:
        results = scanner.scan()
        reporter = JSONReporter(results)
        reporter.write_report()
    except Exception as e:
        logger.error(f"Error during scan: {e}")
        exit(1)

if __name__ == "__main__":
    main()
