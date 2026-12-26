class Solution:
    def matrix(self,matrix,target):
        rows=len(matrix)
        cols=len(matrix[0])
        left=0
        right=rows*cols-1
        while left<=right:
            mid=(left+right)//2
            row=mid//cols
            col=mid%cols
            if matrix[row][col]==target:
                return True
            elif matrix[row][col]<target:
                left=mid+1
            else:
                right=mid-1
        return False
obj=Solution()
matrix=[[1,3,5,7],
        [10,11,16,20],
        [23,30,34,60]]
print(obj.matrix(matrix,3))
print(obj.matrix(matrix,70))
