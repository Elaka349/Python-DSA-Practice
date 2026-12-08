class Solution:
    def Frequency(self,arr):
        count=0
        for i in arr:
            if i==x:
                count+=1
        return count
arr=[1,2,3,3,3,3,4,5]
obj=Solution()
x=3
print("count:",obj.Frequency(arr))
