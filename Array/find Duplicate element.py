class solution:
    def duplicateElement(self,arr):
        freq={}
        for i in arr:
            freq[i]=freq.get(i,0)+1
        result=[]
        for i in freq:
            if freq[i]>1:
                result.append(i)
        return result
arr=[1,2,3,4,2,3,4,5]
obj=solution()
print(obj.duplicateElement(arr))