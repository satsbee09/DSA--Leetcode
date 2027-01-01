class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        lis=[]
        for num in image:
            num.reverse()
            for i in range(len(num)):
                if(num[i]==0):
                    num[i]=1
                else: num[i]=0
            lis.append(num)
        return lis
        
                