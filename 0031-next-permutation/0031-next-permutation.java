
class Solution {
    public void nextPermutation(int[] nums) {

        int n = nums.length;

        if (n <= 1) return;
        int smaller = -1;

        for (int i = n - 2; i >= 0; i--) {
            if (nums[i] < nums[i + 1]) {
                smaller = i;
                break;
            }
        }
        if (smaller == -1) {
            reverse(nums, 0, n - 1);
            return;
        }
        int bigger = n - 1;

        for (int i = n - 1; i > smaller; i--) {
            if (nums[i] > nums[smaller]) {
                bigger = i;
                break;
            }
        }

        int temp = nums[smaller];
        nums[smaller] = nums[bigger];
        nums[bigger] = temp;

        reverse(nums, smaller + 1, n - 1);
    }

    private void reverse(int[] nums, int left, int right) {
        while (left < right) {
            int temp = nums[left];
            nums[left] = nums[right];
            nums[right] = temp;

            left++;
            right--;
        }
    }
}
