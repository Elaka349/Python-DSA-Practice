import math
class solution:
    def max(self,piles,h):
        left=1
        right=max(piles)
        while left<right:
            mid=(left+right)//2
            hours=0
            for i in piles:
                hours=hours+math.ceil(i/mid)
            if hours<=h:
                right=mid
            else:
                left=mid+1
        return left
obj=solution()
print(obj.max([3,6,7,11],8))

