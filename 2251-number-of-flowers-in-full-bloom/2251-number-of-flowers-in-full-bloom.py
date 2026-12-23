class Solution:
    #create two helpers one for lowerbound and the other for upperbound
    def lowerbound(self,nums,target):
        n=len(nums)
        start=0
        end=n-1
        res=n
        while(start<=end):
            mid=start+(end-start)//2
            if(nums[mid]>=target):
                res=mid
                end=mid-1
            else:
                start=mid+1
        return res
    
    #now similarly do for upperbound
    def upperbound(self,nums,target):
        n=len(nums)
        start=0
        end=n-1
        res=n
        while(start<=end):
            mid=start+(end-start)//2
            if(nums[mid]>target):
                res=mid
                end=mid-1
            else:
                start=mid+1
        return res 
    
    def fullBloomFlowers(self, flowers: list[list[int]], people: list[int]) -> list[int]:
        #very good question for application of binary search
        m=len(flowers)
        n=len(people)
        res=[0 for i in range(n)]
        starttime=[]
        endtime=[]
        for i in range(0,m):
            starttime.append(flowers[i][0])
            endtime.append(flowers[i][1])
        #now once we have separated start and end time
        starttime.sort()
        endtime.sort()
        for i in range(0,n):
            bloomedalready=self.upperbound(starttime,people[i])
            diedalready=self.lowerbound(endtime,people[i])
            res[i]=(bloomedalready-diedalready)
        return res



        