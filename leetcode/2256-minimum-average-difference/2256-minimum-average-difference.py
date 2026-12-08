class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        ans=float("inf")
        indx=0
        n=len(nums)
        prefix=[]
        suffix=[]
        sm=0
        sm2=0

        for i in range(n):
            sm+=nums[i]
            prefix.append(sm)
        
        for i in range(n-1,-1,-1):
            sm2+=nums[i]
            suffix.append(sm2)
        
        for i in range(n-1):
            avrg1=prefix[i]//(i+1)
            avrg2=suffix[n-i-2]//(n-i-1)
            diff=abs(avrg1-avrg2)
            if diff <ans:
                indx=i
                ans=diff
            print(diff, i)
        avrg1=prefix[n-1]/n
        diff=abs(avrg1-0)
        if diff<ans:
            indx=n-1
        
        return indx



        
        