file1=input("Enter the source file to be occupied: ")
file2=input("Enter the destination file name: ")

fr=open(file1,"r")
fw=open(file2,"w")

for line in fr:
    fw.write(line)
print("copied successfully")
fr.close()    
fw.close()
