import copy

#  1) Shallow copy => copy.copy()
#  2) deep copy  => copy.deepcopy()

# it working in nexted   loops

# Shallow copy

# org_student = {
#   'name' : 'john' ,
#   'age' : 40 ,
#   'address' : {
#       'city' : 'calicut' ,
#       'pin' : 403820
#   }

# }

# copy_student = copy.copy(org_student)
# copy_student['name'] = 'raju'
# copy_student['address']['city'] = 'delhi'

# print(copy_student)
# print(org_student)

# Deep copy ..


# org_student = {
#   'name' : 'john' ,
#   'age' : 40 ,
#   'address' : {
#       'city' : 'calicut' ,
#       'pin' : 403820
#   }

# }
# copy_student = copy.deepcopy(org_student)
# copy_student['address']['city'] = 'malappuram'

# print(org_student)
# print(copy_student)

# originals_num =[1,2,[40,30]]
# copy_num = copy.deepcopy(originals_num)
# copy_num[2][0]=100

# # print(originals_num[2][0])
# # print(copy_num[2][0])

print(id(originals_num[2][0]))
print(id(copy_num[2][0]))

