class Solution:
    def decryptMessage(self, s: str) -> str:
        h=[c.split('#') for c in list(s.split(' '))]
        res=[]
            
        for p,x in h:
            x=int(x)%26
            tmp=''
            for c in p:
                if ord(c)-x<97:
                    tmp+=chr(ord(c)+26-x)
                else:
                    tmp+=chr(ord(c)-x)

            res.append(tmp)


        return ' '.join(res)