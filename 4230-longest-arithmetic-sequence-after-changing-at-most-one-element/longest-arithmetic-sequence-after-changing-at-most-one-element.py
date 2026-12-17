class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of the longest arithmetic subarray ending at index i
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # right[i]: length of the longest arithmetic subarray starting at index i
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(left)

        for i in range(n):
            # Case 1: Modify nums[i] to extend the subarray ending at i - 1
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Case 2: Modify nums[i] to extend the subarray starting at i + 1
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Case 3: Modify nums[i] to bridge nums[i - 1] and nums[i + 1]
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                # Replacement must be an integer, so diff must be even
                if diff % 2 == 0:
                    d = diff // 2

                    left_len = 1
                    if i - 1 >= 1 and nums[i - 1] - nums[i - 2] == d:
                        left_len = left[i - 1]

                    right_len = 1
                    if i + 1 <= n - 2 and nums[i + 2] - nums[i + 1] == d:
                        right_len = right[i + 1]

                    ans = max(ans, left_len + 1 + right_len)

        return ans