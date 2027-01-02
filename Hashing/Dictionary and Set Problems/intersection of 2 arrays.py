class solution:
    def intersection(self,nums1,nums2):
        s1=set(nums1)
        s2=set(nums2)
        return list(s1&s2)
obj=solution()
print(obj.intersection([1,2,3,4],[3,4,5,6]))