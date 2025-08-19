# Create a new file
file = open("file.pdf", 'w')
file.write("This is a new file!\n")
file.write("Am going to read this file\n")
file.write("I will also write a modified version of this file\n")
file.write("I will also perform exception handling\n")
file.close()

# Create a program that reads a file
file = open("file.pdf", 'r')
content = file.read()
print(content)
file.close()

# A modified version using append
file = open("file.pdf", 'a')
file.write("I will then print the final output\n")
file.close()

file = open("file.pdf", 'r')
content = file.read()
print(content)
file.close()

# A modified version using uppercase
file = open("output.pdf", 'w')
file.write(content.upper())
file.close()
print(content.upper())

# Handling errors using try and except
try:
    file = open("file.txt", 'r')
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File Not Found")
finally:
    print("File Operation Completed")
    file.close()
