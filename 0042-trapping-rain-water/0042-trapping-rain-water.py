class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        leftMax = height[left]
        right = len(height) - 1
        rightMax = height[right]

        ans = 0

        while left < right:
            if height[left] < height[right]:
                if leftMax < height[left]:
                    leftMax = height[left]
                ans += leftMax - height[left]
                left += 1
            
            else:
                if rightMax < height[right]:
                    rightMax = height[right]
                ans += rightMax - height[right]
                right -= 1
            
        return ans
                