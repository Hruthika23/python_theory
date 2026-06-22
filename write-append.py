file_path="hruthika.txt"
content_to_write="Hello,python!\nThis is a new line."
content_to_overwrite="This is the appended content."

with open(file_path,'a')as file:
    file.write(content_to_append)
    print(f'Content appended to '{file_path}.)