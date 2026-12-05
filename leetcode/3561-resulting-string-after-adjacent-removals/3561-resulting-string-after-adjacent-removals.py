class Solution:
    def resultingString(self, s: str) -> str:
        num=ord("a")
        print(ord("z")-97)

        n=len(s)
        stack=[]

        for i in range(n):
            if not stack:
                stack.append(s[i])
            elif (ord(stack[-1])-num)+1==(ord(s[i])-num) or (ord(stack[-1])-num)-1==(ord(s[i])-num):
                stack.pop()
            elif (ord(stack[-1])-num)==25 and (ord(s[i])-num)==0:
                stack.pop()
            elif (ord(s[i])-num)==25 and (ord(stack[-1])-num)==0:
                stack.pop()
            else:
                stack.append(s[i])

        return "".join(stack)

        