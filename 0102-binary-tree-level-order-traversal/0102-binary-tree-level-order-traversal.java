/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    public List<List<Integer>> levelOrder(TreeNode root) {
        Queue<TreeNode> que = new ArrayDeque<>();
        List<List<Integer>> answer = new ArrayList<>();

        if (root == null){
            return answer;
        }
        que.offer(root);

        while (!que.isEmpty()){
            Queue<TreeNode> secq = new ArrayDeque<>();
            List<Integer> a = new ArrayList<>();

            while (!que.isEmpty()){
                TreeNode q = que.poll();
                a.add(q.val);

                if (q.left != null){
                    secq.offer(q.left);
                }

                if (q.right != null){
                    secq.offer(q.right);
                }
            }

            answer.add(a);

            que = secq;
        }

        return answer;
    }
}