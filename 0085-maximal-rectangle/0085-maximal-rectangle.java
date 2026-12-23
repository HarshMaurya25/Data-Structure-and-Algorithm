class Solution {
    public int maximalRectangle(char[][] matrix) {
        int n = matrix.length;
        int m = matrix[0].length;
        int ans = 0;
        int[] heights = new int[n];
        Deque<Integer> stack = new ArrayDeque<>();

        for (int i = m - 1; i >= 0; i--) {
            stack.clear();

            for (int j = 0; j <= n; j++) {
                int curr = 0;
                if (j < n) {
                    heights[j] = (matrix[j][i] == '1') ? heights[j] + 1 : 0;
                    curr = heights[j];
                }

                while (!stack.isEmpty() && heights[stack.peek()] >= curr) {
                    int h = heights[stack.pop()];
                    int width = stack.isEmpty() ? j : j - stack.peek() - 1;
                    ans = Math.max(ans, width * h);
                }

                stack.push(j);
            }
        }

        return ans;
    }
}
