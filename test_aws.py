from aws_config import s3_client, plant_table, S3_BUCKET_NAME

# Test S3 Connection
try:
    s3_client.head_bucket(Bucket=S3_BUCKET_NAME)
    print("S3 Connection Successful!")

except Exception as e:
    print("S3 Connection Failed:", e)


# Test DynamoDB Connection
try:
    plant_table.load()
    print("DynamoDB Connection Successful!")

except Exception as e:
    print("DynamoDB Connection Failed:", e)