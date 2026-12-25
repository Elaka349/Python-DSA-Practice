class solution:
    def search(self,arr,target):
        left=0
        right=len(arr)-1
        while left<=right:
            mid=(left+right)//2
            if arr[mid]==target:
                return mid
            if arr[left]<=arr[mid]:
                if arr[left]<=target<arr[mid]:
                   right=mid-1
                else:
                   left=mid+1
            else:
                if arr[mid]<target<=arr[right]:
                    left=mid+1
                else:
                    right=mid-1
        return -1
obj=solution()
print(obj.search([5,6,7,8,1,2,3],2))
print(obj.search([5,6,7,8,1,2,3],1))
        