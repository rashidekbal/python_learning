
f=open("./test.txt","w")
try:
    f.write("this is written by program")
finally:
    f.close()

with open("./test2.txt","w") as file:
    file.write("another program overwritten this")

