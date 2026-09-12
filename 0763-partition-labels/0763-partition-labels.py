class Solution(object):
    def partitionLabels(self, s):
        """
        :type s: str
        :rtype: List[int]
        """

        # Step 1: Record last occurrence of each character
        last = {c: i for i, c in enumerate(s)}
        
        res = []
        start = end = 0
        
        # Step 2: Traverse string
        for i, c in enumerate(s):
            end = max(end, last[c])  # update furthest boundary
            if i == end:  # partition point
                res.append(end - start + 1)
                start = i + 1
        
        return res

        