"""
Packages : are python function that can be imported in some other code file 
"""

import json

def read_file(filename):
    with open(filename,"r") as file:
        return file.readlines()
    
def write_json(filename,json_object):
    with open(filename,"w+") as file:
        json.dumps(json_object,file)