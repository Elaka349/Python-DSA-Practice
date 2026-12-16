class Solution:
    def SumPair(self,arr,target):
        arr.sort()
        left=0
        right=len(arr)-1
        result=[]
        while left<right:
            total=arr[left]+arr[right]
            if total==target:
                result.append([arr[left],arr[right]])
                left+=1
                right-=1
                while left<right and arr[left]==arr[left-1]:
                    left+=1
                while left<right and arr[right]==arr[right+1]:
                    right-=1
            elif total <target:
                left+=1
            else:
                right-=1
        return result
arr=[1,5,7,-1,5,3,3]
target=6
obj=Solution()
print(obj.SumPair(arr,target))




            

