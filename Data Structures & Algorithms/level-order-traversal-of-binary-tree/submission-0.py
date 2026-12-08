class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result = [] 
        if not root: 
            return result 
        queue = deque()
        queue.append(root)
        while queue:
            size = len(queue)
            level = []
            for i in range(size):
                popped = queue.popleft()
                level.append(popped.val)
                if popped.left:
                    queue.append(popped.left)
                if popped.right:
                    queue.append(popped.right)
            result.append(level)
        return result

