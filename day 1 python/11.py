d1={"a":"apple","b":"banana","c":"cat"}
d1["b"]="ball"

print(d1)

print(d1.keys())

print(d1.values())

print(d1.items())

d1.update({"d":"doll"})

print(d1)

d1.popitem()

print(d1)

print(d1.get("a"))

d1.pop("b")

print(d1)
