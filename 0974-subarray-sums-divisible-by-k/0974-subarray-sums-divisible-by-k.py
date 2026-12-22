class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        mp = defaultdict(int)
        mp[0] = 1
        prefix = 0
        ans = 0

        for n in nums:
            prefix += n
            rem = prefix % k

            ans += mp[rem]
            mp[rem] += 1

        return ans
