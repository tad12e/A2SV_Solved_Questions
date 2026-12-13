class Solution:
    def replaceDigits(self, s: str) -> str:
        ans=""
        lest=["0","1", "2","3", "4", "5", "6", "7", "8", "9"]

        for i in range(len(s)):
            if s[i] in lest:
                a=ord(s[i-1])+int(s[i])
                print(chr(a))
                ans+=chr(a)
            else:
                ans+=s[i]
        return ans

        