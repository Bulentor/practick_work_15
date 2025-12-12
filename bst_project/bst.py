from typing import Any, Tuple, Optional

class TreeNode:
  def __init__(self, key: Any, value: Any):
    self.key = key
    self.value = value
    self.left: Optional[TreeNode] = None
    self.right: Optional[TreeNode] = None

  def __str__(self) -> str:
    return f"TreeNode(key={self.key}, value={self.value})"

class BinarySearchTree:
  def __init__(self):
    self.root: Optional[TreeNode] = None

  def _insert_recursive(self, node: Optional[TreeNode], key: Any, value: Any) -> TreeNode:
    if node is None:
      return TreeNode(key, value)
    if key < node.key:
      node.left = self._insert_recursive(node.left, key, value)
    elif key > node.key:
      node.right = self._insert_recursive(node.right, key, value)
    else:
      node.value = value
    return node

  def _search_recursive(self, node: Optional[TreeNode], key: Any) -> Optional[TreeNode]:
      if node is None or node.key == key:
        return node
        
      if key < node.key:
        return self._search_recursive(node.left, key)
      else:
        return self._search_recursive(node.right, key)

  def _find_min_node(self, node: TreeNode) -> TreeNode:
    current = node
    while current.left is not None:
        current = current.left
    return current

  def _delete_recursive(self, node: Optional[TreeNode], key: Any) -> Optional[TreeNode]:
    if node is None:
      return None

    if key < node.key:
            node.left = self._delete_recursive(node.left, key)
    elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
    else:
      if node.left is None:
        return node.right
      elif node.right is None:
        return node.left
    temp_node = self._find_min_node(node.right)
    node.key = temp_node.key
    node.value = temp_node.value
    node.right = self._delete_recursive(node.right, temp_node.key)
    return node

  def _get_height_recursive(self, node: Optional[TreeNode]) -> int:
    if node is None:
      return -1
        
    left_height = self._get_height_recursive(node.left)
    right_height = self._get_height_recursive(node.right)
        
    return max(left_height, right_height) + 1

  def _is_balanced_recursive(self, node: Optional[TreeNode]) -> Tuple[bool, int]:
    if node is None:
        return True, -1

    left_balanced, left_height = self._is_balanced_recursive(node.left)
    right_balanced, right_height = self._is_balanced_recursive(node.right)

    current_node_balanced = abs(left_height - right_height) <= 1

    is_subtree_balanced = left_balanced and right_balanced and current_node_balanced
    current_height = max(left_height, right_height) + 1

    return is_subtree_balanced, current_height

  def insert(self, key: Any, value: Any) -> None:
    self.root = self._insert_recursive(self.root, key, value)

  def search(self, key: Any) -> Optional[Any]:
    node = self._search_recursive(self.root, key)
    return node.value if node else None

  def delete(self, key: Any) -> None:
    self.root = self._delete_recursive(self.root, key)

  def height(self) -> int:
    return self._get_height_recursive(self.root)

  def is_balanced(self) -> bool:
    balanced, _ = self._is_balanced_recursive(self.root)
    return balanced

  def _inorder_traversal_recursive(self, node: Optional[TreeNode], result: list) -> None:
    if node:
      self._inorder_traversal_recursive(node.left, result)
      result.append((node.key, node.value))
      self._inorder_traversal_recursive(node.right, result)

  def inorder(self) -> list[Tuple[Any, Any]]:
    result = []
    self._inorder_traversal_recursive(self.root, result)
    return result