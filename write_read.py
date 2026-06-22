
# Writing to the file
with open("hruthika.txt", "w") as file:
    file.write("India is a South Asian country, "
               "the world's seventh-largest in land area and "
               "second-most populous, with a rich and diverse culture")

# Reading from the file
fileptr = open("hruthika.txt", "r")
if fileptr:
    print("File is opened successfully")

    content1 = fileptr.read()  
    print("The first read of the file is:", content1)

    fileptr.seek(0)  
    content2 = fileptr.read(10)  
    print("The second read of the file is:", content2)

    content3 = fileptr.read(5)   
    print("The third read of the file is:", content3)
else:
    print("File not opened")

fileptr.close()
