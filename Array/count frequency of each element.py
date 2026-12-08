class solution:
    def countFrequency(self,arr):
        freq={}
        for i in arr:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        return freq
arr=[10,20,30,40,50,10,10]
obj=solution()
print(obj.countFrequency(arr))