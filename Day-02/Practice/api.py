import requests

url = "https://jsonplaceholder.typicode.com/todos/1"

response = requests.get(url=url)
# print(dir(response))
print(response.json())

# status code = 200 ok
#             = 500 internal server KeyError
#             = page not FileNotFoundError
#             = 401 unauthorised access

#print(type(response.json()))

for key,value in response.json().items():
    if key == "userId":
        if value in [1,2,3,4]:
            print("user found")
    # print(key,value)
    # if key == "completed":
    #     if value == False:
    #         print("The data is not completed on server")
