x=20
if x<13:
    print("child")
elif x<20:
    print("teen")
else:
    print("gandmara")
#inline condition cehck 
title="child"if x<13 else "teen " if x<20 else "adult"
print(title)