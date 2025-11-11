v=input("please enter your word")
char=input("please enter your own charecter")
i=0
count=0
while i<len(v):
    if v[i]==char:
        count=count+1
    i=i+1
print("total num of times",char,"has accaurd",count)
