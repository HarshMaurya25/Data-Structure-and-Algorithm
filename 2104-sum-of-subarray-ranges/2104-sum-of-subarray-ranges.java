class Solution {
    public long subArrayRanges(int[] nums) {


        System.out.println(countSmallest(nums));
        System.out.println(countLargest(nums));


        return countLargest(nums) - countSmallest(nums);
        
    }
    public long countSmallest(int[] nums) {
        Stack<int[]> stack = new Stack<>();
        int[] next = new int[nums.length];
        int[] prev = new int[nums.length];

        for (int i = 0 ; i < nums.length ; i++){
            while (!stack.isEmpty() && nums[i] < stack.peek()[0]){
                stack.pop();
            }

            prev[i] = stack.isEmpty() ? -1 : stack.peek()[1];

            stack.push(new int[] {nums[i] , i});
        }

        stack = new Stack<>();

        for (int i = nums.length - 1; i >= 0; i--){
            while (!stack.isEmpty() && nums[i] <= stack.peek()[0]){
                stack.pop();
            }

            next[i] = stack.isEmpty() ? nums.length : stack.peek()[1];

            stack.push(new int[] {nums[i] , i});
        }

        long ans = 0;

        for (int i = 0 ; i < nums.length ; i++){
            ans += (long)(next[i]- i) * (i -prev[i])* nums[i];
        }

        return ans;
    }

    public long countLargest(int[] nums) {
        Stack<int[]> stack = new Stack<>();
        int[] next = new int[nums.length];
        int[] prev = new int[nums.length];

        for (int i = 0 ; i < nums.length ; i++){
            while (!stack.isEmpty() && nums[i] > stack.peek()[0]){
                stack.pop();
            }

            prev[i] = stack.isEmpty() ? -1 : stack.peek()[1];

            stack.push(new int[] {nums[i] , i});
        }

        stack = new Stack<>();

        for (int i = nums.length - 1; i >= 0; i--){
            while (!stack.isEmpty() && nums[i] >= stack.peek()[0]){
                stack.pop();
            }

            next[i] = stack.isEmpty() ? nums.length : stack.peek()[1];

            stack.push(new int[] {nums[i] , i});
        }

        long ans = 0;

        for (int i = 0 ; i < nums.length ; i++){
            ans += (long)(next[i]- i) * (i -prev[i]) * nums[i];
        }

        return ans;
    }
}