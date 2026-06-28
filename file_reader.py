# Open the file in read mode
file = open("student_data.txt", "r")

# Read all contents
content = file.read()

# Print contents
print(content)

# Close the file
file.close()