import boto3

# going more into details 
def get_connection(service):
    return boto3.client(service,region_name="us-east-1")  # creating a client for s3 so that it can call API

def show_buckets(s3_client):
    response = s3_client.list_buckets()

    for bucket in response["Buckets"]:
        print(bucket["Name"])


def create_bucket(s3_client, bucket_name):
    try:
        response = s3_client.create_bucket(
        Bucket=bucket_name)
        if response["ResponseMetadata"] ["HTTPStatusCode"] == 200:
            print("Bucket created succesfully")
        else:
            print("Error occured while creating the bucket")
    except:
        print("Error occured")

def show_region(ec2_client):
    respone = ec2_client.describe_regions()

def upload_to_bucket(s3_client,file_path,bucket_name,key_name):
    s3_client.upload_file(file_path,bucket_name,key_name)
    print("File uploaded successfuly")

s3 = get_connection("s3")
ec2 = get_connection("ec2")
show_buckets(s3)
create_bucket(s3,"Neeraj6101bucket")

upload_to_bucket(s3,"output.json","pankaj6101bucket","pankaj.json")