class Solution():
    def search(self,arr,target):
        count=0
        for i in range(len(arr)):
            if arr[i]==target:
                count+=1
        return count
obj=Solution()
print(obj.search([10,20,30,10,10,40],10))


        
