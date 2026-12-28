class solution:
    def shipdays(self,weight,days):
        left=max(weight)
        right=sum(weight)
        while left<right:
            mid=(left+right)//2
            current=0
            required_days=1
            for weights in weight:
                if current+weights>mid:
                    required_days+=1
                    current=0
                current+=weights
            if required_days<=days:
                right=mid
            else:
                left=mid+1
        return left
obj=solution()
print(obj.shipdays([1,2,3,4,5,6,7,8,9,10],5))