class Solution:
    def square(self,n):
        left=0
        right=n
        result=0
        while left<=right:
            mid=(left+right)//2
            if mid*mid==n:
                return mid
            elif mid*mid<n:
                left=mid+1
            else:
                right=mid-1
        return right
obj=Solution()
print(obj.square(30))
print(obj.square(25))
print(obj.square(36))