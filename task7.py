Binary = [1,0,0,1,0,1]
index = [5,4,3,2,1,0]
total = 0

for rank,indexs in zip(Binary,index):
    total += rank * (2 ** indexs)


print(total)