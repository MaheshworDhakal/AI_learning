with open("student.txt", "a+") as file:
    file.write("\nSubject: Artificial Intelligence")
    file.seek(0)  # Move the file pointer to the beginning
    data=file.read()
    print(data)