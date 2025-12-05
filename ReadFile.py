file = open('text.txt')

#read line by line
line = file.readline()
while line!= "":
    print(line)
    line = file.readline()
print(file.read(2))
file.close()

