import json
#First way
# def read_logs():
#     file = open("app.log","r") # file open
#     print(file.readlines())  #file operation
#     file.close()  # close
#read_logs()

#second way
# def read_logs():
#     with open("app.log","r") as file:  #fileopen
#         print(file.readlines())  # file operation
# read_logs()

def read_logs():
    with open("app.log","r") as file:  #fileopen
          
          return file.readlines()  # file operation

def analyze(lines):
        log_count = {
            "INFO": 0,
            "WARNING": 0,
            "ERROR":0
        }
        for line in lines:
            if "INFO" in line:
                log_count.update({"INFO": log_count["INFO"]+1})
            elif "WARNING" in line:
                log_count.update({"WARNING": log_count["WARNING"]+1})
            elif "ERROR" in line:
                log_count.update({"ERROR": log_count["ERROR"]+1})
            else:
                pass
        return log_count

def write_json(counts):
     with open("output.json","w+") as json_file:
          json.dump(counts,json_file)


lines = read_logs()
counts = analyze(lines)
write_json(counts)
#print("log counts are: ",counts)
# read_logs()
