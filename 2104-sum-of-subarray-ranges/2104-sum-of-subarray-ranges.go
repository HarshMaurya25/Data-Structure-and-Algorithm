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
    arr := make([]int , len(nums))
    arr2 := make([]int , len(nums))


    for idx , num := range nums {
        for len(stack) != 0 && def(num, stack[len(stack) - 1][0], true){
            stack = stack[:len(stack) - 1]
        }

        if len(stack) != 0 {
            arr[idx] = stack[len(stack) - 1][1]
        }else{
            arr[idx] = -1
        }

        stack = append(stack, []int {num, idx})
    }
    stack = make([][]int, 0)

    for idx , num := range slices.Backward(nums) {
        for len(stack) != 0 && def(num, stack[len(stack) - 1][0], false){
            stack = stack[:len(stack) - 1]
        }

        if len(stack) != 0 {
            arr2[idx] = stack[len(stack) - 1][1]
        }else{
            arr2[idx] = len(nums)
        }

        stack = append(stack, []int {num, idx})
    }

    var ans int64

    for idx, num := range nums{
        x := idx - arr[idx]
        y := (arr2[idx]) - idx

        ans += int64(x) * int64(y) *int64(num)
    }

    return ans
}