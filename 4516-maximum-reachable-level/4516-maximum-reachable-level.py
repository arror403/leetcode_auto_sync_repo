class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while 1:
            if x==100: return 100
            
            if x<70 and t>=fastRate: 
                x+=1
                t-=fastRate
            elif x>=70 and t>=slowRate:
                x+=1
                t-=slowRate
            else:
                break

        return x