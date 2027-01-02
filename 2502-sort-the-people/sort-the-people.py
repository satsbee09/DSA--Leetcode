class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        dic=[]
        for k,x in zip(names,heights):
            dic.append((x,k))
        
        dic.sort(reverse=True)
        result=[]
        for heights,names in dic:
            result.append(names)
        return result
