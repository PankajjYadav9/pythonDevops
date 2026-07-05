info = {
    "name" : "Pankaj Bhaiya", #str
    "city" : "Pune", #str
    "qualification": "MscIT",
      "age" : 29, #str
      "Salary": 22.5, #float
      "married": True, #bool
      "favrouties" : ["teaching","movies",18]
}
print("i live in",info["city"])
print("I love",info.get("favrouties","Not foubd"))
info.update({"channel": "TrainWithPankaj"})
print(info)
print(dir(info))

print(dir(info))

for key,value in info.items():
    print(key,value)
