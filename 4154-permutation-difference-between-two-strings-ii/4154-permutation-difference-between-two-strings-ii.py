class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        map = defaultdict(deque)

        for i, a in enumerate(s):
            if a in map:
                map[a].append(i)
            else:
                map[a] = [i]

        ans = 0
        for i , a in enumerate(t[::-1]):
            l = map[a]
            i = len(t) - i - 1


            if len(l) == 1:
                del map[a]
                ans += abs(l[-1] - i)
            else:
                ans += abs(l[-1] - i)
                map[a].pop()
                

        return ans