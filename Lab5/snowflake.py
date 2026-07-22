"""
Author: Mousa Almajdoubeh
Description: Draws a Koch snowflake using recursive and stack methods.
"""
import turtle
import time
from memory_profiler import memory_usage


class KochSnowflake:
    """Draw and compare recursive and stack-based Koch snowflakes."""
    def __init__(self, init_length=500, init_depth=3):
        """Initialize the snowflake's starting length, depth, and turtle."""
        self.t = None

        # Length of one edge at depth 0
        self.init_length = init_length

        # Number of recursive layers to draw
        self.init_depth = init_depth

    def init_turtle(self):
        """Initialize the turtle and move it to the starting position."""

        screen = turtle.Screen()
        screen.setup(width=800, height=700)
        screen.title("Koch Snowflake")
        screen.bgcolor("white")

        # Force the canvas background to remain white on Mac
        screen.getcanvas().configure(bg="black")

        t = turtle.Turtle()
        t.speed(0)
        t.pencolor("green")    # Replace the black line with this
        t.shape("turtle")    # Add this directly below it
        t.pensize(2)

        # Move without drawing to the starting location
        t.penup()
        t.goto(-200, -200)
        t.setheading(0)
        t.pendown()

        self.t = t

    ######################
    # Draw curve methods #
    ######################

    def draw_curve_recursive(self):
        """The entry point into the recursive curve method."""
        self.draw_curve_recursive_helper(
            self.init_length,
            self.init_depth
        )

    def draw_curve_recursive_helper(self, length, depth):
        """Draw one Koch curve recursively."""

        # Raise an error if depth is negative
        if depth < 0:
            raise ValueError("Depth cannot be negative")

        # Base case
        elif depth == 0:
            self.t.forward(length)

        # Recursive case
        else:
            # Each new segment is one-third of the original length
            smaller_length = length / 3

            # Draw the first smaller curve
            self.draw_curve_recursive_helper(smaller_length, depth - 1)

            # Turn outward
            self.t.right(60)

            # Draw the second smaller curve
            self.draw_curve_recursive_helper(smaller_length, depth - 1)

            # Turn across the peak
            self.t.left(120)

            # Draw the third smaller curve
            self.draw_curve_recursive_helper(smaller_length, depth - 1)

            # Return to the original direction
            self.t.right(60)

            # Draw the fourth smaller curve
            self.draw_curve_recursive_helper(smaller_length, depth - 1)

    def draw_curve_stack(self):
        """Draw one Koch curve using a stack."""

        commands = [
            ("add_curve", self.init_length, self.init_depth)
        ]

        while commands:
            command = commands.pop()
            if command[0] == "add_curve":
                length = command[1]
                depth = command[2]

                if depth < 0:
                    raise ValueError("Depth cannot be negative")

                elif depth == 0:
                    self.t.forward(length)

                else:
                    smaller_length = length / 3
                    smaller_depth = depth - 1

                    # Add commands backward because the stack uses LIFO
                    commands.append(
                        ("add_curve", smaller_length, smaller_depth)
                    )
                    commands.append(("turn_right", 60))

                    commands.append(
                        ("add_curve", smaller_length, smaller_depth)
                    )
                    commands.append(("turn_left", 120))

                    commands.append(
                        ("add_curve", smaller_length, smaller_depth)
                    )
                    commands.append(("turn_right", 60))

                    commands.append(
                        ("add_curve", smaller_length, smaller_depth)
                    )

            elif command[0] == "turn_right":
                self.t.right(command[1])

            elif command[0] == "turn_left":
                self.t.left(command[1])
    ##########################
    # Draw snowflake methods #
    ##########################

    def draw_snowflake_recursive(self):
        """Draw the three sides using the recursive curve method."""

        self.init_turtle()

        for _ in range(3):
            self.draw_curve_recursive()
            self.t.left(120)

            # Clear the recursive drawing before running the stack version
        #turtle.clearscreen()

    def draw_snowflake_stack(self):
        """Draw the three sides using the stack curve method."""

        self.init_turtle()

        for _ in range(3):
            self.draw_curve_stack()
            self.t.left(120)

            # Clear the stack drawing after it finishes
        #turtle.clearscreen()

    ##########################
    # Compare the approaches #
    ##########################

    def compare_snowflake(self):
        """Compare the time and memory used by both approaches."""

        rec_time, rec_mem = self.get_time_and_mem(
            self.draw_snowflake_recursive
        )

        nonrec_time, nonrec_mem = self.get_time_and_mem(
            self.draw_snowflake_stack
        )

        print(f"Recursive memory usage: {rec_mem} MB")
        print(f"Non-recursive memory usage: {nonrec_mem} MB")
        print()
        print(f"Recursive time taken: {rec_time:.5f} s")
        print(f"Non-recursive time taken: {nonrec_time:.5f} s")

    def get_time_and_mem(self, func):
        """Find the time and memory used by the given function."""

        # Start the timer
        time_start = time.perf_counter()

        # Run the function and record memory usage
        mem_usage = memory_usage(
            (func,),
            include_children=True,
            multiprocess=True
        )

        # End the timer
        time_end = time.perf_counter()

        # Calculate total time and memory
        time_taken = time_end - time_start
        mem_used = max(mem_usage) - min(mem_usage)

        return time_taken, mem_used


if __name__ == "__main__":
    s = KochSnowflake(500, 3)
    s.draw_snowflake_recursive()
    # Keep the Turtle Graphics window open
    turtle.done()