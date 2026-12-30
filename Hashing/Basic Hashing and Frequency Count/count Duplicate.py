class solution:
    def duplicate(self,arr):
        seen=set()
        for num in arr:
            if num in seen:
                return True
            seen.add(num)
        return False
obj=solution()
print(obj.duplicate([1,2,3,4]))
print(obj.duplicate([1,2,3,1]))