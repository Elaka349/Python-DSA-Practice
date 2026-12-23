class Solution:
    def search(self,arr,target):
        result=[]
        for i in range(len(arr)):
            if arr[i]==target:
                result.append(i)
        return result
obj=Solution()
print(obj.search([1,2,3,2,1,1,4,1],1))