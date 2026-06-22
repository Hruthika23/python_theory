file_path = "hruthika.txt"

content_to_write = "Hello,python!\nThis is a new line."
content_to_overwrite = "This is the new content."
content_to_append = "\nThis is the append content."

# Write into file
with open(file_path, "w") as file:
    file.write(content_to_write)

print("Content written to file")

# Read file
with open(file_path, "r") as file:
    content = file.read()

print("Content in file:")
print(content)

# Overwrite file
with open(file_path, "w") as file:
    file.write(content_to_overwrite)

print("File overwritten")

# Append to file
with open(file_path, "a") as file:
    file.write(content_to_append)

print("Content appended")

# Read final content
with open(file_path, "r") as file:
    final_content = file.read()

print("Final content in file:")
print(final_content)