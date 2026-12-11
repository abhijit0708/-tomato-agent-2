import boto3

# AWS Configuration
AWS_REGION = "ap-southeast-2"

S3_BUCKET_NAME = "agri-super-agent-images-abhijit"

DYNAMODB_TABLE_NAME = "PlantDiagnosis"


# Create AWS Session
session = boto3.Session(
    region_name=AWS_REGION
)


# Connect to S3
s3_client = session.client("s3")


# Connect to DynamoDB
dynamodb = session.resource("dynamodb")

plant_table = dynamodb.Table(DYNAMODB_TABLE_NAME)


print("AWS Configuration Loaded Successfully!")