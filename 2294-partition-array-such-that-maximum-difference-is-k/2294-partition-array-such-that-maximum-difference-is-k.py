class Solution:
    def partitionArray(self, nums: list[int], k: int) -> int:
        #this is solved using sorting+greedy
        nums.sort()
        n=len(nums)
        i=0
        count=0
        while(i<n):
            start=nums[i]
            count+=1
            while(i<len(nums) and nums[i]-start<=k):
                #so here we will keep consider adding these elements
                i+=1
        return count




        