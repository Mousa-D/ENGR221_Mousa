"""
Author: Mousa Almajdoubeh
Description: Draws and compares Koch snowflakes using recursive
and stack-based methods with interactive keyboard controls.
"""

import turtle
import time
from memory_profiler import memory_usage


class KochSnowflake:
    """Draw and compare recursive and stack-based Koch snowflakes."""

    def __init__(self, init_length=500, init_depth=2):
        """Initialize the snowflake's length, depth, and Turtle objects."""

        self.screen = None
        self.t = None
        self.writer = None

        # Length of one side of the snowflake
        self.init_length = init_length

        # Current recursion depth
        self.init_depth = init_depth

        # Prevent the depth from becoming too large or negative
        self.min_depth = 0
        self.max_depth = 5

        # Message displayed inside the Turtle window
        self.message = "Press R or S to draw a snowflake."

    def init_turtle(self):
        """Initialize the screen, drawing turtle, and text turtle."""

        self.screen = turtle.Screen()
        self.screen.setup(width=800, height=700)
        self.screen.title("Interactive Koch Snowflake Visualizer")
        self.screen.bgcolor("white")

        # Force the canvas background to remain white on Mac
        self.screen.getcanvas().configure(bg="white")

        # Create the drawing turtle
        self.t = turtle.Turtle()
        self.t.speed(0)

        # Change the cursor into a turtle
        self.t.shape("turtle")

        # Make the turtle icon green
        self.t.fillcolor("green")

        # Default drawing color
        self.t.pencolor("red")
        self.t.pensize(2)

        # Create a second hidden turtle for writing instructions
        self.writer = turtle.Turtle()
        self.writer.hideturtle()
        self.writer.penup()
        self.writer.pencolor("black")

        self.reset_position()
        self.setup_controls()
        self.update_display()

    def reset_position(self):
        """Move the turtle to the snowflake's starting position."""

        self.t.penup()
        self.t.goto(-200, -200)
        self.t.setheading(0)
        self.t.pendown()

    def prepare_drawing(self, color):
        """Clear the old drawing and prepare for a new one."""

        self.t.clear()
        self.reset_position()
        self.t.pencolor(color)

    #####################
    # Keyboard controls #
    #####################

    def setup_controls(self):
        """Connect keyboard keys to program methods."""

        # Recursive drawing
        self.screen.onkey(self.draw_snowflake_recursive, "r")
        self.screen.onkey(self.draw_snowflake_recursive, "R")

        # Stack drawing
        self.screen.onkey(self.draw_snowflake_stack, "s")
        self.screen.onkey(self.draw_snowflake_stack, "S")

        # Compare time and memory
        self.screen.onkey(self.compare_snowflake, "c")
        self.screen.onkey(self.compare_snowflake, "C")

        # Clear the drawing
        self.screen.onkey(self.clear_drawing, "x")
        self.screen.onkey(self.clear_drawing, "X")

        # Change recursion depth
        self.screen.onkey(self.increase_depth, "Up")
        self.screen.onkey(self.decrease_depth, "Down")

        # Allow the screen to receive keyboard input
        self.screen.listen()

    def increase_depth(self):
        """Increase the recursion depth by one."""

        if self.init_depth < self.max_depth:
            self.init_depth += 1
            self.message = (
                f"Depth increased to {self.init_depth}. "
                "Press R or S to redraw."
            )
        else:
            self.message = f"Maximum depth is {self.max_depth}."

        self.update_display()

    def decrease_depth(self):
        """Decrease the recursion depth by one."""

        if self.init_depth > self.min_depth:
            self.init_depth -= 1
            self.message = (
                f"Depth decreased to {self.init_depth}. "
                "Press R or S to redraw."
            )
        else:
            self.message = "Depth cannot be negative."

        self.update_display()

    def clear_drawing(self):
        """Clear the snowflake from the screen."""

        self.t.clear()
        self.reset_position()

        self.message = "Drawing cleared. Press R or S to draw again."
        self.update_display()

    def update_display(self):
        """Display instructions, current depth, and program results."""

        self.writer.clear()
        self.writer.goto(-380, 315)

        instructions = (
            "R: Recursive     S: Stack     C: Compare\n"
            "Up/Down: Change depth     X: Clear\n"
            f"Current depth: {self.init_depth}\n"
            f"{self.message}"
        )

        self.writer.write(
            instructions,
            align="left",
            font=("Arial", 13, "normal")
        )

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

        if depth < 0:
            raise ValueError("Depth cannot be negative")

        # Base case
        elif depth == 0:
            self.t.forward(length)

        # Recursive case
        else:
            smaller_length = length / 3

            self.draw_curve_recursive_helper(
                smaller_length,
                depth - 1
            )

            self.t.right(60)

            self.draw_curve_recursive_helper(
                smaller_length,
                depth - 1
            )

            self.t.left(120)

            self.draw_curve_recursive_helper(
                smaller_length,
                depth - 1
            )

            self.t.right(60)

            self.draw_curve_recursive_helper(
                smaller_length,
                depth - 1
            )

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

                    # Add commands backward because a stack uses LIFO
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
        """Draw the snowflake using recursion."""

        self.message = "Drawing recursive snowflake in red..."
        self.update_display()

        # Recursive version is red
        self.prepare_drawing("red")

        for _ in range(3):
            self.draw_curve_recursive()
            self.t.left(120)

        self.message = (
            f"Recursive snowflake complete at depth "
            f"{self.init_depth}."
        )
        self.update_display()

        # Return keyboard focus to the Turtle window
        self.screen.listen()

    def draw_snowflake_stack(self):
        """Draw the snowflake using the stack method."""

        self.message = "Drawing stack snowflake in blue..."
        self.update_display()

        # Stack version is blue
        self.prepare_drawing("blue")

        for _ in range(3):
            self.draw_curve_stack()
            self.t.left(120)

        self.message = (
            f"Stack snowflake complete at depth "
            f"{self.init_depth}."
        )
        self.update_display()

        self.screen.listen()

    ##########################
    # Compare the approaches #
    ##########################

    def measure_recursive(self):
        """Draw the recursive version during performance testing."""

        self.prepare_drawing("red")

        for _ in range(3):
            self.draw_curve_recursive()
            self.t.left(120)

        self.screen.update()

    def measure_stack(self):
        """Draw the stack version during performance testing."""

        self.prepare_drawing("blue")

        for _ in range(3):
            self.draw_curve_stack()
            self.t.left(120)

        self.screen.update()

    def compare_snowflake(self):
        """Compare the time and memory used by both approaches."""

        self.message = "Running time and memory comparison..."
        self.update_display()

        # Hide the turtle while measuring
        self.t.hideturtle()

        # Turn off animation so both methods are measured fairly
        self.screen.tracer(0, 0)

        rec_time, rec_mem = self.get_time_and_mem(
            self.measure_recursive
        )

        stack_time, stack_mem = self.get_time_and_mem(
            self.measure_stack
        )

        # Turn normal screen updates back on
        self.screen.tracer(1, 0)
        self.t.showturtle()
        self.screen.update()

        # Print results in the terminal
        print()
        print(f"Current depth: {self.init_depth}")
        print(f"Recursive memory usage: {rec_mem:.5f} MB")
        print(f"Stack memory usage: {stack_mem:.5f} MB")
        print()
        print(f"Recursive time taken: {rec_time:.5f} seconds")
        print(f"Stack time taken: {stack_time:.5f} seconds")

        # Display results inside the Turtle window
        self.message = (
            "Comparison complete\n"
            f"Recursive: {rec_time:.5f} s, {rec_mem:.5f} MB\n"
            f"Stack: {stack_time:.5f} s, {stack_mem:.5f} MB"
        )

        self.update_display()
        self.screen.listen()

    def get_time_and_mem(self, func):
        """Find the time and memory used by a function."""

        time_start = time.perf_counter()

        mem_usage = memory_usage(
            (func,),
            interval=0.01
        )

        time_end = time.perf_counter()

        time_taken = time_end - time_start

        if mem_usage:
            mem_used = max(mem_usage) - min(mem_usage)
        else:
            mem_used = 0

        return time_taken, mem_used

    def run(self):
        """Start the interactive Koch snowflake program."""

        self.init_turtle()
        turtle.done()


if __name__ == "__main__":
    s = KochSnowflake(500, 2)
    s.run()