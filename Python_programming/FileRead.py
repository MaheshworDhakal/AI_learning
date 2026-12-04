file = open("student.txt", "r")

data = file.read() #read the entire file 
#data=file.readline() # read the first line of the file

print(data)

file.close()