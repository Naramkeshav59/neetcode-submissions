class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numToFreq = {}
        for num in nums:
            numToFreq[num] = 1 + numToFreq.get(num, 0)
        freqToNum = {}

        for num, freq in numToFreq.items():
            freqToNum[freq] = freqToNum.get(freq, [])
            freqToNum[freq].append(num)
        
        res = []
        freq = len(nums) 
        while(freq >= 0 and len(res) < k):
            if freq in freqToNum:
                res.extend(freqToNum[freq])
            freq-=1
        return res


        