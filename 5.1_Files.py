fhandle=open("file1.txt")
# Read first two lines from file1.txt
with open('file1.txt', 'r') as f1:
    line1 = f1.readline()
    line2 = f1.readline()

# Write them to file2.txt
with open('file2.txt', 'w') as f2:
    f2.write(line1)
    f2.write(line2)

# Read and print contents of file2.txt
with open('file2.txt', 'r') as f2:
    print(f2.read(), end='')