func nextGreaterElement(nums1 []int, nums2 []int) []int {
    var stack []int
    hashmap := make(map[int]int)

    for _ , num := range slices.Backward(nums2) {
        if len(stack) == 0{
            hashmap[num] = -1
        } else if num < stack[len(stack) - 1]{
            hashmap[num] = stack[len(stack) - 1]
        } else {
            for len(stack) > 0 && num > stack[len(stack) - 1] {
                stack = stack[:len(stack)-1]
            }
            if len(stack) == 0 {
                hashmap[num] = -1
            }else{
                hashmap[num] = stack[len(stack) - 1]
            }
        }
        stack = append(stack , num)
    }

    for idx , num := range nums1 {
        nums1[idx] = hashmap[num]
    }
    return nums1
}