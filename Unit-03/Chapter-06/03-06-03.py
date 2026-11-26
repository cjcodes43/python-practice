tri_leng = int(input())

for i in range(tri_leng, 0, -1):
    for j in range(i, 0, -1):
        if j > 1:
            print(j, end=" ")
        else:
            print(j)
     