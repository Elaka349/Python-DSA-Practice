class solution:
    def mostfrequency(self,arr):
        count={}
        for num in arr:
            count[num]=count.get(num,0)+1
        maximum=max(count.values())
        result=[]
        for num in arr:
            if count[num]==maximum:
                result.append(num)
        return min(result)
obj=solution()
print(obj.mostfrequency([2,3,4,2,3,4,1]))

        