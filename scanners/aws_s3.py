import boto3
import botocore.exceptions
from core.base_scanner import BaseScanner
import logging

logger = logging.getLogger(__name__)

class AWSS3Scanner(BaseScanner):
    def __init__(self, region: str, config=None):
        super().__init__(config)
        self.region = region
        self.s3_client = boto3.client("s3", region_name=region)
        logger.info(f"AWS S3 Scanner initialized for region: {region}")
    
    def scan(self, config=None) -> dict:
        buckets = []
        config = config or self.config
        
        try:
            response = self.s3_client.list_buckets()
            for bucket in response["Buckets"]:
                bucket_name = bucket["Name"]
                try:
                    public_access = self._check_public_access(bucket_name)
                    encryption = self._check_encryption(bucket_name)
                    logging_enabled = self._check_logging(bucket_name)
                    
                    buckets.append({
                        "bucket": bucket_name,
                        "public_access": public_access,
                        "encryption": encryption,
                        "logging": logging_enabled,
                        "mitre_attck": []
                    })
                except botocore.exceptions.ClientError as e:
                    logger.warning(f"Error scanning bucket {bucket_name}: {e}")
                except Exception as e:
                    logger.error(f"Unexpected error scanning bucket {bucket_name}: {e}")
        except botocore.exceptions.ClientError as e:
            logger.error(f"Error listing buckets: {e}")
        except Exception as e:
            logger.error(f"Unexpected error listing buckets: {e}")
        
        return {"buckets": buckets}
    
    def _check_public_access(self, bucket_name: str) -> bool:
        try:
            response = self.s3_client.get_public_access_block(Bucket=bucket_name)
            return not response["PublicAccessBlockConfiguration"]["BlockPublicAcls"]
        except botocore.exceptions.ClientError:
            return True
        except Exception as e:
            logger.error(f"Error checking public access for bucket {bucket_name}: {e}")
            return None
    
    def _check_encryption(self, bucket_name: str) -> bool:
        try:
            response = self.s3_client.get_bucket_encryption(Bucket=bucket_name)
            return True
        except botocore.exceptions.ClientError:
            return False
        except Exception as e:
            logger.error(f"Error checking encryption for bucket {bucket_name}: {e}")
            return None
    
    def _check_logging(self, bucket_name: str) -> bool:
        try:
            response = self.s3_client.get_bucket_logging(Bucket=bucket_name)
            return "LoggingEnabled" in response
        except botocore.exceptions.ClientError:
            return False
        except Exception as e:
            logger.error(f"Error checking logging for bucket {bucket_name}: {e}")
            return None
    
    def get_mitre_mapping(self) -> dict:
        return {
            "T1566": ["public_access"],
            "T1566.001": ["public_access"],
            "T1566.002": ["public_access"],
            "T1566.003": ["public_access"]
        }
