#Numeric Datatypes -  int, float,long,complex
a = 100
print(type(a))
b =100.25
print(type(b))
c = 100+3j
print(type(c))

#String DataTypes:
a = "String in a Double Quote"
b = 'String in a Single Quote'
print(a)
print(b)
#using "," to concatenate
print(a,"concated with", b)

#using "+" to concatenate
print(a+"concated with"+b)

#List DataTypes
a =[1,2,3,4]
print(a)
a = ["hello","world"]
print(a)

a = ["hello",1,"abc",2]
print(a)
print(a[2])
print(a[1:4])
a.insert(3,"dec")
print(a)
a.append("End")
print(a)
a[2] ="ABC"#update
del a[0]
print(a)

#Tuple Data type is immutable (we cannot nodify the declared data)

a =  (1,2,3,"value",4,"abc")

print(a)

#Dictionary Datatype - key:value pair

a ={1:"firtname",2:"Surname","abc":1}
print(a["abc"])

#add value in Dictionary
dict ={}
dict["firstname"] = "Preethy"
dict[1] = "abc"
print(dict)