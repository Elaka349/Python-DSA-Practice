arr=[10,30,50,40,60]
largest=float('-inf')
smallest=float('-inf')
for i in arr:
    if i>largest:
        second_largest=largest
        largest=i
    elif i>second_largest and i!=largest:
        second_largest=i
print("second largest:",second_largest)
        
