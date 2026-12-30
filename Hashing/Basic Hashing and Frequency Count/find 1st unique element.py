class solution:
    def unique(self,arr):
        count={}
        for num in arr:
            count[num]=count.get(num,0)+1
        for num in arr:
            if count[num]==1:
                return num
        return -1
obj=solution()
print(obj.unique([1,2,3,4,2,3,4,5,1]))
                
