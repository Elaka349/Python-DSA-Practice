class Solution:
    def sumpair(self,arr,target):
        left=0
        right=len(arr)-1
        while left<right:
            total=arr[left]+arr[right]
            if total==target:
                return[arr[left],arr[right]]
            elif total<target:
                left+=1
            else:
                right-=1
        return()
arr=[3,4,7]
target=10
obj=Solution()
print(obj.sumpair(arr,target)) 