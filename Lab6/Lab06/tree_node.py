
"""
Author: Mousa Almajdoubeh
Last updated: July 23, 2026
Description: Defines the TreeNode class used to create, organize,
search, and traverse a tree structure.
"""

from enum import Enum


class TreeNode:
    def __init__(self, name, node_type, data=None):
        self.name = name
        self.node_type = node_type
        self.data = data
        self.parent = None
        self.children = []


    def add_child(self, child) -> None:
        """Add a child node and set its parent to the current node."""
        self.children.append(child)
        child.parent = self


    def remove_child(self, child) -> None:
        """Remove a child node if it exists and clear its parent."""
        if child in self.children:
            self.children.remove(child)
            child.parent = None


    def is_leaf(self) -> bool:
        """Return True if the current node has no children."""
        return len(self.children) == 0


    def depth(self) -> int:
        """Return the number of edges between this node and the root."""
        depth_count = 0
        current_node = self

        while current_node.parent is not None:
            depth_count += 1
            current_node = current_node.parent

        return depth_count


    def height(self) -> int:
        """Return the longest distance from this node to a leaf."""
        if self.is_leaf():
            return 0

        return 1 + max(child.height() for child in self.children)


    def find(self, name):
        """Return the node with the given name, or None if not found."""
        if self.name == name:
            return self

        for child in self.children:
            found_node = child.find(name)

            if found_node is not None:
                return found_node

        return None


    def print_tree(self, indent=0):
        """Print the tree using indentation to show each level."""
        print("    " * indent + str(self))

        for child in self.children:
            child.print_tree(indent + 1)


    def __str__(self):
        """Return the node's name as a string."""
        return self.name


    class NodeType(Enum):
        SCHOOL = "School"
        PROGAM = "Program"
        FACULTY = "Faculty"

        @classmethod
        def init_from_str(cls, node_type):
            return cls[node_type.strip().upper()]


if __name__ == "__main__":
    root = TreeNode("Engineering", TreeNode.NodeType.SCHOOL)

    comp_e = TreeNode("CompE", TreeNode.NodeType.PROGAM)
    root.add_child(comp_e)

    ee = TreeNode("EE", TreeNode.NodeType.PROGAM)
    root.add_child(ee)

    kubota = TreeNode("Kubota", TreeNode.NodeType.FACULTY)
    comp_e.add_child(kubota)

    qin = TreeNode("Qin", TreeNode.NodeType.FACULTY)
    comp_e.add_child(qin)

    root.print_tree()