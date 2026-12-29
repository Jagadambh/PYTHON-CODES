class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)
        left = [1] * n
        right = [1] * n

        left[1] = 2
        right[n - 2] = 2

        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = min(n, max(left) + 1)

        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]

            if diff % 2 != 0:
                continue

            d = diff // 2
            a = b = 1

            if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                a = left[i - 1]

            if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                b = right[i + 1]

            ans = max(ans, a + 1 + b)

        return ans