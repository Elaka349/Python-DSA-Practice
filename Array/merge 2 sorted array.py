class Solution:
    def mergeArrays(self,arr1,arr2):
        left=0
        right=0
        result=[]
        while left<len(arr1) and right<len(arr2):
            if arr1[left]<arr2[right]:
                result.append(arr1[left])
                left+=1
            else:
                result.append(arr2[right])
                right+=1
        while left<len(arr1):
            result.append(arr1[left])
            left+=1
        while right<len(arr2):
            result.append(arr2[right])
            right+=1
        return result
arr1=[1,3,5,7,9]
arr2=[2,4,6,8,10]
obj=Solution()
print(obj.mergeArrays(arr1,arr2))

