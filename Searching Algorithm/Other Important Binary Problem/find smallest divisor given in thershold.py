import math
class solution:
    def smallest(self,arr,threshold):
        left=1
        right=max(arr)
        while left<right:
            mid=(left+right)//2
            total=0
            for i in arr:
                total+=math.ceil(i/mid)
            if total<=threshold:
                right=mid
            else:
                left=mid+1
        return left
obj=solution()
print(obj.smallest([1,2,5,9],6))