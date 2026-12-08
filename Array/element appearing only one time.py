class solution:
    def SingleTime(self,arr):
        freq={}
        for i in arr:
            freq[i]=freq.get(i,0)+1
        result=[]
        for i in arr:
            if freq[i]==1:
                result.append(i)
        return result
arr=[1,2,3,1,2,3,4]
obj=solution()
print("Single Time:",obj.SingleTime(arr))