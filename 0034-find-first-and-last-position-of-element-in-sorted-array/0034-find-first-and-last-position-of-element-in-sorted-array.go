func searchRange(nums []int, target int) []int {
    low := 0
    high := len(nums) - 1
    ans := []int{-1, -1}

    var mid int = (low + high)/2

    for low < high{
        mid = (low + high)/2

        if nums[mid] < target {
            low = mid + 1
        }else {
            high = mid
        }
    }
    if low < len(nums) && nums[low] == target{
            ans[0] =  low
    }else{
        ans[0] = -1
    }

    low = 0
    high = len(nums) - 1
    idx := -1
    for low <= high{
        mid = (low + high)/2

        if nums[mid] <= target {
            idx = mid
            low = mid + 1
        }else {
            high = mid - 1
        }
    }
    if idx != -1 && nums[idx] == target{
        ans[1] = idx
    }else{
        ans[1] = -1
    }
    return ans
}