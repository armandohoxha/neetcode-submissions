class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        consecutive = 0
        accumulated = 0
        for num in nums:
            if num == 1:
                consecutive += 1
                accumulated = max(consecutive, accumulated)
            else:
                consecutive = 0
        
        return accumulated
                