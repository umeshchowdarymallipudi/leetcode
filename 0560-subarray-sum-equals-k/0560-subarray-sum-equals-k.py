class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        count = 0
        prefix_sum = 0
        count_map = {0:1}

        for num in nums:
            prefix_sum+= num

            if (prefix_sum - k) in count_map:
                count += count_map[prefix_sum - k]

            count_map[prefix_sum]= count_map.get(prefix_sum,0)+1

        return count
        