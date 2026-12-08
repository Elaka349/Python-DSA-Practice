class solution:
    def LeastElement(self,arr):
        freq={}
        for i in arr:
            freq[i]=freq.get(i,0)+1
        return min(freq,key=freq.get)
arr=[1,2,2,3,4,5,2,3]
obj=solution()
print("least Element:",obj.LeastElement(arr))