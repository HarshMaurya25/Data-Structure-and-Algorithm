class Solution {
    public int sumSubarrayMins(int[] arr) {
        Stack<int[]> stack = new Stack<>();
        int[] nextSmaller = new int[arr.length];
        int[] prevSmaller = new int[arr.length];

        int lastIdx = arr.length - 1;

        for (int i = lastIdx; i >= 0; i--) {
            int num = arr[i];

            if (!stack.isEmpty() && num < stack.peek()[0]) {
                while (!stack.isEmpty() && num < stack.peek()[0]) {
                    stack.pop();
                }

                if (!stack.isEmpty()) {
                    nextSmaller[i] = stack.peek()[1];
                } else {
                    nextSmaller[i] = arr.length;
                }

                stack.push(new int[] { num, i });
            } else {
                if (!stack.isEmpty()) {
                    nextSmaller[i] = stack.peek()[1];
                } else {
                    nextSmaller[i] = arr.length;
                }

                stack.push(new int[] { num, i });
            }
        }

        stack = new Stack<>();

        for (int i = 0; i <= lastIdx; i++) {
            int num = arr[i];

            if (!stack.isEmpty() && num <= stack.peek()[0]) {
                while (!stack.isEmpty() && num <= stack.peek()[0]) {
                    stack.pop();
                }

                if (!stack.isEmpty()) {
                    prevSmaller[i] = stack.peek()[1];
                } else {
                    prevSmaller[i] = -1;
                }

                stack.push(new int[] { num, i });
            } else {
                if (!stack.isEmpty()) {
                    prevSmaller[i] = stack.peek()[1];
                } else {
                    prevSmaller[i] = -1;
                }

                stack.push(new int[] { num, i });
            }
        }

        System.out.println(Arrays.toString(prevSmaller));
        System.out.println(Arrays.toString(nextSmaller));

        int MOD = 1_000_000_007;
        long ans = 0;

        for (int i = 0; i < arr.length; i++) {
            long left = i - prevSmaller[i];
            long right = nextSmaller[i] - i;
            ans = (ans + left * right * arr[i]) % MOD;
        }

        return (int) ans;
    }
}