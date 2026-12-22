func largestRectangleArea(heights []int) int {
    stack := make([]int , 0 , len(heights) + 1)
    ans := 0
    n := len(heights)

    for i := 0 ; i <= n ; i++ {
        curr_h := 0 
        if i < n {
            curr_h = heights[i]
        }

        for len(stack) != 0 && heights[stack[len(stack) - 1]] >= curr_h {
            h := heights[stack[len(stack) - 1]] 
            stack = stack[:len(stack) - 1]

            width := i

            if len(stack) != 0 {
                width = i - stack[len(stack) - 1] - 1
            }

            ans = max(ans, h * width)
        }

        stack = append(stack , i)
    }

    return ans
}