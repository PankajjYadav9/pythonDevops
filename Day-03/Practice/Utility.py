import boto3

class AWSutils:
    def __init__(self):
        self.s3 = self.get_connection("s3")
        self.ec2 = self.get_connection("ec2")

    def get_connection(self,service):
        return boto3.client(service,region_name="us-east-1")  # creating a client for s3 so that it can call API

    def show_buckets(self):
        response = self.s3.list_buckets()

        for bucket in response["Buckets"]:
            print(bucket["Name"])


    def create_bucket(self, bucket_name):
        try:
            response = self.s3_client.create_bucket(
            Bucket=bucket_name)
            if response["ResponseMetadata"] ["HTTPStatusCode"] == 200:
                print("Bucket created succesfully")
            else:
                print("Error occured while creating the bucket")
        except:
            print("Error occured")

    def show_region(self):
        respone = self.ec2_client.describe_regions()

    def upload_to_bucket(self,file_path,bucket_name,key_name):
        self.s3_client.upload_file(file_path,bucket_name,key_name)
        print("File uploaded successfuly")

print("start")
if __name__ == "__main__":
    print("Enter")
    aws = AWSutils()
    print("Ping Pong")
    aws.show_buckets()
print("Exit")
# s3 = get_connection("s3")
# ec2 = get_connection("ec2")
# show_buckets(s3)
# create_bucket(s3,"Neeraj6101bucket")

# upload_to_bucket(s3,"output.json","pankaj6101bucket","pankaj.json")