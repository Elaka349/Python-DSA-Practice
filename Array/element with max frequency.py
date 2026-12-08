class Solution:
    def maxFreq(self,arr):
        freq={}
        max_element=arr[0]
        for i in arr:
            freq[i]=freq.get(i,0)+1
        for i in freq:
            if freq[i]>freq[max_element]:
                max_element=i
        return max_element
arr=[1,2,3,1,2,4,5]
obj=Solution()
print("Max_Freq=",obj.maxFreq(arr))


            