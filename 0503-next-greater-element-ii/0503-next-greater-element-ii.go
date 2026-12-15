func nextGreaterElements(nums []int) []int {
	var stack []int = slices.Clone(nums)
	slices.Reverse(stack)
    var ans []int = make([]int, len(nums))

	for idx, num := range slices.Backward(nums) {
		if len(stack) == 0 {
			ans[idx] = -1
			stack = append(stack, num)
		} else if num < stack[len(stack)-1] {
			ans[idx] = stack[len(stack)-1]
			stack = append(stack, num)
		} else {
			for len(stack) > 0 && num >= stack[len(stack)-1] {
                stack = stack[:len(stack)-1]
			}

            if len(stack) == 0 {
                ans[idx] = -1
            }else {
                ans[idx] = stack[len(stack)-1]
            }
			    stack = append(stack, num)
		}

	}
    return ans
}