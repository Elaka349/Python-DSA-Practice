class solution:
    def frequencyCount(self,arr):
        count={}
        for num in arr:
            count[num]=count.get(num,0)+1
        return count
obj=solution()
print(obj.frequencyCount([1,2,4,5,3,4,2]))