class solution:
    def union(self,nums1,nums2):
        result=set(nums1)
        for num in nums2:
            result.add(num)
        return sorted(result)
obj=solution()
print(obj.union([2,4,6,8],[1,3,5,7,9]))