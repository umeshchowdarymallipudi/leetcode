class Solution(object):
    def firstMissingPositive(self, nums):
        
        """
        :type nums: List[int]
        :rtype: int
        """
  
        n = len(nums)
        
        # Step 1: Place each number in its correct position if possible
        i = 0
        while i < n:
            correct_idx = nums[i] - 1
            if 1 <= nums[i] <= n and nums[i] != nums[correct_idx]:
                nums[i], nums[correct_idx] = nums[correct_idx], nums[i]
            else:
                i += 1
                
        # Step 2: Find the first index where the number doesn't match the index + 1
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
                
        # Step 3: If all 1 to n are present, the answer is n + 1
        return n + 1
        