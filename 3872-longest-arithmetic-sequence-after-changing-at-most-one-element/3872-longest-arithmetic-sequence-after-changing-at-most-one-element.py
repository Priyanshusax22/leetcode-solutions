
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        pre = [[0, 0] for _ in range(n)]
        pre[0][0] = 1
        ans = 1

        for i in range(1, n):
            d = nums[i] - nums[i - 1]

            if i > 1 and pre[i - 1][1] == d:
                pre[i][0] = pre[i - 1][0] + 1
            else:
                pre[i][0] = 2

            pre[i][1] = d
            ans = max(ans, pre[i][0])

        if ans == n:
            return n

        ans += 1
        suf = [[0, 0] for _ in range(n)]
        suf[n - 1][0] = 1

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]

            if i < n - 2 and suf[i + 1][1] == d:
                suf[i][0] = suf[i + 1][0] + 1
            else:
                suf[i][0] = 2

            suf[i][1] = d

        for i in range(1, n - 1):
            d = nums[i + 1] - nums[i - 1]

            if d % 2 != 0:
                continue

            diff = d // 2

            if pre[i - 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + 2)

            if suf[i + 1][1] == diff:
                ans = max(ans, suf[i + 1][0] + 2)

            if pre[i - 1][1] == diff and suf[i + 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + suf[i + 1][0] + 1)

        return ans