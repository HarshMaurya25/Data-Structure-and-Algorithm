func subArrayRanges(nums []int) int64 {
    return helper(nums, greater) - helper(nums , smaller)
}

func greater(a , b int, equal bool) bool {
    if equal{
        return a >= b
    }
    return a > b
}

func smaller(a , b int, equal bool) bool {
    if equal {
        return a <= b
    }
    return a < b
}

func helper(nums []int , def func(a , b int, e bool) bool) int64{
    stack := make([][]int, 0)
    stack2 := make([][]int, 0)
    arr := make([]int , len(nums))
    arr2 := make([]int , len(nums))


    for idx , num := range nums {
        n := len(nums) - idx - 1
        num2 := nums[n]

        for len(stack) != 0 && def(num, stack[len(stack) - 1][0], true){
            stack = stack[:len(stack) - 1]
        }

        for len(stack2) != 0 && def(num2, stack2[len(stack2) - 1][0], false){
            stack2 = stack2[:len(stack2) - 1]
        }

        if len(stack) != 0 {
            arr[idx] = stack[len(stack) - 1][1]
        }else{
            arr[idx] = -1
        }

        if len(stack2) != 0 {
            arr2[n] = stack2[len(stack2) - 1][1]
        }else{
            arr2[n] = len(nums)
        }

        stack = append(stack, []int {num, idx})
        stack2 = append(stack2, []int {num2, n})
    }

    var ans int64

    for idx, num := range nums{
        x := idx - arr[idx]
        y := (arr2[idx]) - idx

        ans += int64(x) * int64(y) *int64(num)
    }

    return ans
}