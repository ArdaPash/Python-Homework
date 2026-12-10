empty = {}
student = {"name":"mia"}
other = dict(name="leo",year=2)
pairs = [("x",10),("y",20)]
coords = dict(pairs)
print(coords) #{"x":10, "y": 20}
print(type(empty)) # <class "dict">

grades = { "Mia": 84, "Leo": 91}
print(grades["Leo"]) # 91
print(Mia in grades) # True 
print(84 in grades) # False
# grades ["Zoe"] raises KeyError
print(len(grades)) # 2 


grades = {'Mia': 84, 'Leo': 0}

print(grades.get('Zoe'))  # none
print(grades.get('Zoe', 0)) # 0
print(grades.get('Leo', 100)) # 0

if 'Zoe' in grades:
    print(grades['Zoe'])
else:
    print('Not found')



    grades = {"Mia": 84, "Leo": 91}
grades["Zoe"] = 77
grades ["Mia"] = 90
removed = grades. pop("Leo")
print(removed) 
print(grades) 
print(grades, pop("unknown", None))






data = {1: 'one', '1': 'text'}

print(data[1], data['1'])

seats = {(2, 5): 'Mia', (3, 1): 'Leo'}

print(seats[(2, 5)])  # Mia
data[[2, 5]] = 'Zoe'  # TypeError olcak
data[{'a': 1}] = 'Zoe'  # TypeError   olcakkkkkkkk








grades = {'Mia': 84, 'Leo': 91}

print(list(grades.keys()))  # ['Mia', 'Leo'] olucak

for name in grades.keys():
   print(name)
for name in grades:
   print(name, grades[name])




grades = {'Mia': 84, 'Leo': 91, 'Zoe': 84}

print(list(grades.values()))
[84, 91, 84]
total = 0

for score in grades.values():
   total += score

print(total)  # 259 olucak





grades = {'Mia': 84, 'Leo': 91}

print(list(grades.items()))

for name, score in grades.items():
   print(f'{name}: {score}')




d = {'a': 1, 'b': 2}
view = d.keys()
snapshot = list(view)
d['c'] = 3
print(list(view))  # ['a', 'b', 'c']    ;)
print(snapshot)    # ['a', 'b']      ;)



stock = {"pen":5, "book": 0, "bag":0}
for name in list(stock.keys():
     if stock[name] == 0:
    del stock[name]



student = {"name": "katya", "grade": 4.8}
class student:
   def__init__(self,name,grade):
   self.name 












class car:
   def__init__(self,model,color):
   self.model = model
   self.color = color
   self.speed = 0

   def paint(self, color):
      self.color = color

car = Car("Tesla", "White")
car.paint("Blue")