"""
Author: Mousa Almajdoubeh
Last updated: July 23, 2026
Description: Imports engineering faculty information from an Excel file
and organizes the professors into a tree structure.
"""

import pandas as pd

from professor import Professor
from faculty_visualizer import FacultyVisualizer
from tree_node import TreeNode
from preferences import Preferences

class ENGR_Faculty:
    def __init__(self):
        
        # Dictionary containing the faculty nodes
        # Keys are last names, values are Professors
        self.faculty_dict = self.import_faculty()

        # Tree representing the Engineering faculty
        self.program_structure = self.build_structure()

        # Visualize the faculty tree
        self.visualizer = FacultyVisualizer(
            self.program_structure, self.faculty_dict)

        
    def import_faculty(self):
        """ Reads the Excel file containing the faculty member information
            and adds them to the faculty dictionary """
        
        # The dictionary to store the faculty
        faculty_dict = {}

        # Read the Excel file into a pandas data frame
        df = pd.read_excel(Preferences.FACULTY_FILE)

        # Add each row of the data frame (professor) to the dictionary
        df.apply((lambda x: self.add_prof(x, faculty_dict)), axis=1)

        return faculty_dict


    def add_prof(self, prof, faculty_dict) -> None:
        """Create a Professor object and add it to the faculty dictionary."""

        new_professor = Professor(
            prof["FirstName"],
            prof["LastName"],
            prof["Rank"],
            prof["Program"],
            prof["Office"]
        )

        faculty_dict[new_professor.last_name] = new_professor


    def build_structure(self) -> TreeNode:
        """Build and return a tree containing the programs and professors."""

        # We are all under the School of Engineering
        root = TreeNode(
            "School of Engineering",
            TreeNode.NodeType.SCHOOL
        )

        # Create a node for each School of Engineering program
        for program in Professor.Program:
            program_node = TreeNode(
                program.value,
                TreeNode.NodeType.PROGAM
            )

            root.add_child(program_node)

        # Add each professor underneath their correct program
        for professor in self.faculty_dict.values():

            # Find the professor's program node
            program_node = root.find(professor.program.value)

            # Create a faculty node containing the Professor object as data
            faculty_node = TreeNode(
                professor.last_name,
                TreeNode.NodeType.FACULTY,
                professor
            )

            program_node.add_child(faculty_node)

        return root

    def visualize_faculty(self):
        """ Build and show the tree visualizing the faculty """
        self.visualizer.run()
        

if __name__ == '__main__':
    f = ENGR_Faculty()
    f.visualize_faculty()