class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:  
        less,ans,sortedNums={},[],sorted(nums)
        for i in range(len(nums)):
            if sortedNums[i] not in less:
                less[sortedNums[i]]=i

        for i in range(len(nums)):
            ans.append(less[nums[i]])
        return ans
        

        
        