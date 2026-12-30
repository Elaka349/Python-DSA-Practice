class solution:
    def duplicate(self,arr):
        count={}
        result=[]
        for num in arr:
            count[num]=count.get(num,0)+1
        for num in count:
            if count[num]>1:
                result.append(num)
        return result
obj=solution()
print(obj.duplicate([1,1,2,3,4,4,5,5,6]))