class solution:
    def majority(self,arr):
        count={}
        for num in arr:
            count[num]=count.get(num,0)+1
            if count[num]>len(arr)//2:
                return num
        return -1
obj=solution()
print(obj.majority([3,4,3]))