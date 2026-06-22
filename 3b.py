# Step 1: Write lines to hruthika.txt
lines_to_write = [
    "First line of text.\n",
    "Second line with more information.\n",
    "Third and final line."
]

with open("hruthika.txt", "w") as file:
    file.writelines(lines_to_write)


with open("hruthika.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()

print(f"First line: {line1.strip()}")  
print(f"Second line: {line2.strip()}")
