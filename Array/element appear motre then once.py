class Solution:
    def FindRepeated(self,arr):
        freq={}
        result=[]
        for i in arr:
            freq[i]=freq.get(i,0)+1
        for i in freq:
            if freq[i]>1:
                result.append(i)
        return result
arr=[1,2,3,4,3,2,1,5]
obj=Solution()
print(obj.FindRepeated(arr))