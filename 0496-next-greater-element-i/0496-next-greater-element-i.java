class Solution {
    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        Map<Integer , Integer> hashmap = new HashMap<>();
        Stack<Integer> stack = new Stack<>();

        for (int i = nums2.length-1 ; i >= 0 ; i--){
            int num = nums2[i];

            if (stack.empty()){
                stack.push(num);
                hashmap.put(num , -1);
            }else if (stack.peek() > num){
                hashmap.put(num , stack.peek());
                stack.push(num);
            }else{
                while(!stack.empty() && stack.peek() < num){
                    stack.pop();
                }
                if(stack.empty()){
                    hashmap.put(num , -1);
                }else{
                    hashmap.put(num , stack.peek());
                }
                stack.push(num);
            }
        }

        int[] answer = new int[nums1.length];
        int i = 0;
        for (int num : nums1){
            answer[i++] = hashmap.get(num);
        }

        return answer;

    }
}