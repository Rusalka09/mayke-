
a = ('kairat','raimberdiev')
n = list(a)
n.append('16')
res =  tuple(n)
print(res)

info = {'name':'asan'}

student = {'jibek': 82, 'tima': 55}
print(student)

student = {
    'name': "aliya",
    'age': 22
}


print(student.values())
print(student.keys())
print(student.items())
student.popitem()
print(student)
print(student.get('name'))
student.pop('name')

student.update()
print(student)