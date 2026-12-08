arr=[20,30,80,60,10,5]
smallest=float('inf')
largest=float('inf')
for i in arr:
    if i<smallest:
        second_smallest=smallest
        smallest=i
    elif i>second_smallest and i!=smallest:
        second_smallest=i
print("2nd smallest:",second_smallest)
