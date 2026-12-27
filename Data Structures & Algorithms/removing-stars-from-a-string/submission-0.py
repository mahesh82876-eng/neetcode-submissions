class Solution:
    def removeStars(self, s: str) -> str:
        stack=[]

        for i in range(s):
            if s[i]=="*":
                stack.pop(s[i-1])
                i +=1
            else:
                stack.append(s[i])
        return stack
