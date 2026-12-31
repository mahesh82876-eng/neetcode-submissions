class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res=[0]*len(temperatures)
        stack=[]
        for i ,t in enumerate(temperature):
            while stack and t>stack[-1][0]:
                stackt,stackind=stack.pop()
                res[stackind]=(i-stackind)
            stack.append9[t,i]
        return res