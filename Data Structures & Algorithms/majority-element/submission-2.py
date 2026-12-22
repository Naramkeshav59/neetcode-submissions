class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        vote = 0

        for i in range(len(nums)):

            if vote == 0:
                majEle = nums[i]
            
            if nums[i] == majEle:
                vote+=1
            else:
                vote-=1

        return majEle
