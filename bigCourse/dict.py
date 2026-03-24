d = {"key" : "2212", "age": 19, "name": "Anna"}
print(d)

list1= ["name", "lastname", "age", "rost"]
r = dict(name= 'Anna', lastname = 'Crijanovschi', age= 19, rost= 180)
print(r)

print( ' ')

d["country"] = "France"
print(d.get("country"))

dict1 = {"profession": "CEO", "seat": 31}
dict1["country"] = "UAE"
print(dict1)

print(d.update(dict1))
print(d)


t = (1, 'apple', 'Bordakoff')
t2  = (3, 'banana', 'Andeiiscringe')
print(t + t2)
#t[0] = 7 # the cannot be changed
#print(t)