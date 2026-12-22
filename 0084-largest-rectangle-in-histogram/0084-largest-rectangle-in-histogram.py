class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        nextG = heights[:]
        stack = []

        def nextGreater():
            stack = []

            for i in range(len(heights) - 1, -1 , -1):
                prevIdx = len(heights)

                while stack and stack[-1][0] >= heights[i]:
                    stack.pop()
                
                if stack:
                    prevIdx = stack[-1][1]

                stack.append((heights[i] , i))
                nextG[i] = prevIdx
        
        nextGreater()
        ans = 0
        for idx, h in enumerate(heights):
            prevIdx = -1
            while stack and stack[-1][0] >= h:
                stack.pop()

            if stack:
                prevIdx = stack[-1][1]
            
            stack.append((h , idx))
            ans = max(ans , (nextG[idx] - 1 - prevIdx)* h)

        return ans
