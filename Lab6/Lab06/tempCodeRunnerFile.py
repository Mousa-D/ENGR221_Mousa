""" TODO Your program header """

from enum import Enum


class TreeNode:
    def __init__(self, name, node_type, data=None):
        self.name = name
        self.node_type = node_type
        self.data = data
        self.parent = None
        self.children = []


    def add_child(self, child) -> None:
        """ TODO Add a docstring here """
        pass # Remove this line after you implement your method


    def remove_child(self, child) -> None:
        """ TODO Add a docstring here """
        pass # Remove this line after you implement your method


    def is_leaf(self) -> bool:
        """ TODO Add a docstring here """
        pass # Remove this line after you implement your method


    def depth(self) -> int:
        """ TODO Add a docstring here """
        pass # Remove this line after you implement your method


    def height(self) -> int:
        """ TODO Add a docstring here """
        pass # Remove this line after you implement your method


    def find(self, name):
        """ TODO Add a docstring here """
        pass # Remove this line after you implement your method


    def print_tree(self, indent=0):
        """ Prints the tree with indentation. """
        print("    " * indent + str(self))

        for child in self.children:
            child.print_tree(indent + 1)


    def __str__(self):
        return self.last_name
    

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