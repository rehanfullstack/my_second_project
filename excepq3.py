#Acces a dictionry key safely

try:
    d = {"a":1,"b":2}
    print(d["c"])
except KeyError:
    print("key not found")
    