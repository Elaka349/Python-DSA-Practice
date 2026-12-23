class Solution:
    def search(self,arr,target):
        for i in range(len(arr)):
            if arr[i]==target:
                return i
        return -1
obj=Solution()
print(obj.search([10,20,30,40,20],20))
