class Solution:
    def count(self,arr,target):
        first=self.firstfind(arr,target)
        last=self.lastfind(arr,target)
        if first==-1:
          return 0
        return last-first+1
    def firstfind(self,arr,target):
       left=0
       right=len(arr)-1
       result=-1
       while left<=right:
        mid=(left+right)//2
        if arr[mid]==target:
            result=mid
            right=mid-1
        elif arr[mid]<target:
             left=mid+1
        else:
             right=mid-1
       return result
    def lastfind(self, arr, target):

        left = 0
        right = len(arr) - 1
        result = -1

        while left <= right:

            mid = (left + right) // 2

            if arr[mid] == target:
                result = mid
                left = mid + 1

            elif arr[mid] < target:
                left = mid + 1

            else:
                right = mid - 1

        return result

obj=Solution()
print(obj.count([1,2,2,2,2,3,4,5,6],2))
        
        

