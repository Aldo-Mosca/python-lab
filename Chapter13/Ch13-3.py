# JSON !
import json

data = '''{
    "name": "Aldo",
    "phone": {
        "type" : "intl",
        "number" : "+1 408 555 1212"
    },
    "email" : {
       "hide" : "yes"
    }
}'''

info = json.loads(data) # "loads" -> "load from string"
print('name:', info['name'])
print('hide:', info["email"]["hide"])

input2 = '''[
    { 
        "id" : "001",
        "x" : "2",
        "name" : "Aldo"
    },
    {
        "id" : "007",
        "x" : "7",
        "name" : "James"
    }
]'''

print("=========================================")

info1 = json.loads(input2)
print('user count', len(info1))
for item in info1:
    print('Name:', item["name"])
    print("id:", item['id'])
    print("attribute:", item["x"])

print("=========================================")
