class solution:
    def mostFreq(self,arr):
        freq={}
        for i in arr:
            freq[i]=freq.get(i,0)+1
        return max(freq,key=freq.get)
arr=[1,2,3,1,1,2,2,3]
obj=solution()
print(obj.mostFreq(arr))