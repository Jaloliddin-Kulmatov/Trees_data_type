class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def maxDepth(root: TreeNode) -> int:
    if not root:
      return 0
    left_depth = maxDepth(root.left)
    right_depth = maxDepth(root.right)

    return 1 + max(left_depth, right_depth)


# 2

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def Symmetric(root1, root2):
    if not root1 and not root2:
      return True
    if not root1 or not root2:
      return False
    if root1.val != root2.val:
      return False

    return Symmetric(root1.right, root2.left) and Symmetric(root1.left, root2.right)


def isSymmetric(root: TreeNode) -> bool:
    return Symmetric(root, root)


#3

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def height(node):
    if not node:
      return 0
    return 1+ max(height(node.left),  height(node.right))

    return diameter

def diameterOfBinaryTree(root: TreeNode) -> int:
    if not root:
      return 0

    left_height = height(root.left)
    right_height = height(root.right)

    current_diameter = left_height + right_height

    return current_diameter

# 4

from collections import deque

def levelOrder(root) -> list:
    if not root:
        return []

    levels = []
    queue = deque([root])

    while queue:
        n = len(queue)
        level = []

        for _ in range(n):
            node = queue.popleft()
            level.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        levels.append(level)

    return levels

#5

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def dfs(node, current):
    if not node:
      return 0
    current = current * 10 +node.val

    if not node.left and not node.right:
      return current
    return dfs(node.left, current) + dfs(node.right, current)
def sumNumbers(root: TreeNode) -> int:
  return dfs(root, 0)

#6

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def isValidBST(root: TreeNode, min_=float("-inf"), max_=float("inf")) -> bool:
    if not root: return True

    if not min_ < root.val < max_:
        return False

    return isValidBST(root.left, min_, root.val) and isValidBST(root.right, root.val, max_)


