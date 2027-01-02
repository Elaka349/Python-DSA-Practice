class solution:
    def isIsomorphic(self,a,b):
        if len(a)!=len(b):
            return False
        map1={}
        map2={}
        for s,t in zip(a,b):
            if s in map1 and map1[s]!=t:
                return False
            if t in map2 and map2[t]!=s:
                return False
            map1[s]=t
            map2[t]=s
        return True
obj=solution()
print(obj.isIsomorphic("egg","add"))
print(obj.isIsomorphic("foo","bar"))