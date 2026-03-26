#core behaviour need to hanlde crash and close manually
f=open("./test.txt","w")
try:
    f.write("this is written by program")
finally:
    f.close()

# handles everything own its own
with open("./test2.txt","w") as file:
    file.write("another program overwritten this")
