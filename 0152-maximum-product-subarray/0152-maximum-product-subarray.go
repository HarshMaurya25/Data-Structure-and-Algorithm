func maxProduct(nums []int) int {
    n := nums[0]
    ans, cmin , cmax := n, n ,n

    for _ ,num := range nums[1:] {
        pmax := cmax

        cmax = max(num, cmax*num, cmin*num)
		cmin = min(num, cmin*num, pmax*num)

        ans = max(ans , cmax)
    }

    return ans
}