class Solution:
    def replaceDigits(self, s: str) -> str:
        res=""
        alpha="abcdefghijklmnopqrstuvwxyz"

        for i in range(len(s)):
            if i%2:
                res+=alpha[ord(s[i-1])-97+int(s[i])]
            else:
                res+=s[i]

                
        return res