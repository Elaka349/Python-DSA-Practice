arr=[9,5,4,8,7,2,1]
even=[]
odd=[]
for i in arr:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
even.sort()
odd.sort()
new_arr=even+odd
print(new_arr)

