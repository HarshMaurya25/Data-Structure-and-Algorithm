func productExceptSelf(nums []int) []int {
    noZero := 1
    zero := 0

    for _ , num := range nums {
        if num != 0 {
            noZero *= num
        }else {
            zero += 1
        }
    }

    ans := make([]int ,len(nums))
    if zero > 1 {
        return ans
    }
    for i , num := range nums {
        if num == 0 {
            ans[i] = noZero
        }else if zero == 0{
            ans[i] = noZero/num
        }
    }

    return ans
}