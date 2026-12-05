class Solution:
    def resultingString(self, s: str) -> str:
        d=[ord(c) for c in s]
        t=[]
        diff={1,-1,25,-25}

        for c in d:
            if not t:
                t.append(c)
            elif (t[-1]-c) in diff:
                t.pop()
            else:
                t.append(c)

        return ''.join([chr(x) for x in t])