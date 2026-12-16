# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.arr = []
        self.itr = 0

        def dfs(root):
            if not root:
                return
            
            dfs(root.left)
            self.arr.append(root.val)
            dfs(root.right)

        dfs(root)
        

    def next(self) -> int:
        res = self.arr[self.itr]
        self.itr += 1
        return res
        

    def hasNext(self) -> bool:
        return True if self.itr < len(self.arr) else False
        


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()