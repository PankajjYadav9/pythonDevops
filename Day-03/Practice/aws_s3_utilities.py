import boto3

s3_client = boto3.client("s3")  # creating a client for s3 so that it can call API

response = s3_client.list_buckets()

for bucket in response["Buckets"]:
    print(bucket["Name"])