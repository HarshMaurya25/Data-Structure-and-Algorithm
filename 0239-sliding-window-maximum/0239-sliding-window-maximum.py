class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque([])
        ans = []

        left , right = 0,k - 1

        for i in range(0 , k):
            while dq and dq[-1][0] < nums[i]:
                dq.pop()
            
            dq.append((nums[i], i))
        
        while right < len(nums):

            while dq and dq[-1][0] < nums[right]:
                dq.pop()
            
            dq.append((nums[right], right))

            while dq and dq[0][1] < left:
                dq.popleft()
            
            ans.append(dq[0][0])
            left += 1
            right +=1
        
        return ans

