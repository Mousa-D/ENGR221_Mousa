""" TODO
Author: Mousa Al-majdoubeh
Implements selection sort, insertion sort, and bubble sort
for the sorting algorithm visualizer.
"""

import random
import time

from preferences import Preferences

class SortingAlgorithms:
    def __init__(self):
        # The algorithm to sort
        self.array = []

        # Any indices to highlight
        self.inner_idx = -1
        self.outer_idx = -1 

        # A string representing the current sorting algorithm
        self.current_alg = None

        # Store the method of the sorting algorithm being run
        self.alg_method = None
    
    def create_new_array(self, length=Preferences.NUM_ELEMENTS) -> list:
        """ Create a new array to sort """
        return [random.randint(0, Preferences.MAX_VAL) \
                      for _ in range(length)]
    
    def get_next_step(self) -> None:
        """ Updates the value of self.selected_idx whenever we reach 
            a "yield" statement in any of the below sorting algorithms. """
        
        try:
            # Treats the current sorting algorithm as an iterator
            # and sets self.selected_idx to be the next "element"
            self.outer_idx, self.inner_idx = next(self.alg_method)
        # Clear the selected_idx value when we reach the end of the method
        except StopIteration:
            self.outer_idx, self.inner_idx = -1, -1

    def restart(self, new_alg, length=Preferences.NUM_ELEMENTS) -> None:
        """ Restart the sorting process with the new algorithm. 
            Creates a new array to sort. """
        
        self.current_alg = new_alg
        self.alg_method = {
            "selection" : self.selection_sort,
            "insertion" : self.insertion_sort,
            "bubble" : self.bubble_sort
        }[self.current_alg]()
        self.array = self.create_new_array(length)
        self.outer_idx, self.inner_idx = -1, -1

    def selection_sort(self):
        """ Sort the array from smallest to largest using selection sort.
            This is a generator function that pauses at each yield statement.
        """

        # Get the total number of elements in the array
        n = len(self.array)

        # Move through each position in the array
        for i in range(n):

            # Highlight the current position that needs the smallest value
            yield -1, i

            # Assume the current position contains the smallest value
            min_idx = i

            # Search through the remaining unsorted part of the array
            for j in range(i + 1, n):

                # Highlight the smallest value and the value being compared
                yield min_idx, j

                # If a smaller value is found, save its index
                if self.array[j] < self.array[min_idx]:
                    min_idx = j

            # Swap the smallest value with the value at position i
            self.array[i], self.array[min_idx] = (
                self.array[min_idx],
                self.array[i]
            )

            # Highlight the two positions that were swapped
            yield i, min_idx
                

    def insertion_sort(self):
        """ Sort the array from smallest to largest using insertion sort.
            This generator pauses at each yield statement for visualization.
        """

        # Begin with the second item because the first item is already sorted
        for i in range(1, len(self.array)):

            # Start at the current item's position
            j = i

            # Highlight the current item
            yield -1, j

            # Continue checking values to the left
            while j > 0:

                # Highlight the two values being compared
                yield j - 1, j

                # Swap the values if they are in the wrong order
                if self.array[j - 1] > self.array[j]:
                    self.array[j - 1], self.array[j] = (
                        self.array[j],
                        self.array[j - 1]
                    )

                    # Highlight the two values after the swap
                    yield j - 1, j

                    # Move one position to the left
                    j -= 1

                # Stop if the item is already in the correct position
                else:
                    break

    def bubble_sort(self):
        """ Sort the array from smallest to largest using bubble sort.
            This generator pauses at each yield for visualization.
        """

        # Get the number of elements in the array
        n = len(self.array)

        # Make multiple passes through the array
        for i in range(n - 1):

            # Compare neighboring values in the unsorted section
            for j in range(n - 1 - i):

                # Highlight the two neighboring values being compared
                yield j, j + 1

                # Swap the values if they are in the wrong order
                if self.array[j] > self.array[j + 1]:
                    self.array[j], self.array[j + 1] = (
                        self.array[j + 1],
                        self.array[j]
                    )

                    # Highlight the values after they are swapped
                    yield j, j + 1

    def get_runtime(self) -> float:
        """ Returns the length of time (in seconds) that it took for 
            the function_to_run to sort a list of length list_length """

        # Get the time before running
        start_time = time.time()
        # Sort the given list
        for _ in self.alg_method:
            pass
        # Get the time after running
        end_time = time.time()
        # Return the difference
        return end_time - start_time

if __name__ == "__main__":
    algorithms = ["selection", "insertion", "bubble"]
    sizes = [100, 1000, 10000]

    for algorithm in algorithms:
        print()
        print(algorithm.title(), "Sort")

        for size in sizes:
            s = SortingAlgorithms()
            s.restart(algorithm, size)
            runtime = s.get_runtime()

            print(size, "items:", runtime, "seconds")