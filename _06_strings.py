sentence='lorem ipsum'
print(sentence)
print(sentence[0:4])
print(len(sentence))
splitted=sentence.split(" ")
for i in splitted:
    print(i)
joint = ",".join(splitted)
print(joint)
