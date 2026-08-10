"""
Author: Mousa Almajdoubeh
Last updated: July 27, 2026
Description: Displays an interactive School of Engineering faculty tree,
shows faculty statistics, and animates the search path to a professor.
"""

import pygame

from preferences import Preferences


class FacultyVisualizer:
    """Display and interact with the School of Engineering faculty tree."""

    # Extra-credit animation colors
    PATH_COLOR = (0, 120, 255)
    CURRENT_NODE_COLOR = (255, 111, 0)

    # Extra-credit dashboard colors
    PANEL_COLOR = (245, 247, 250)
    PANEL_BORDER_COLOR = (90, 90, 90)
    PANEL_TEXT_COLOR = (25, 25, 25)

    BAR_COLORS = [
        (66, 133, 244),
        (52, 168, 83),
        (251, 188, 5),
        (234, 67, 53)
    ]

    # Time between each highlighted node
    ANIMATION_DELAY_MS = 500

    def __init__(self, root, faculty):
        """Initialize the faculty tree, faculty dictionary, and display."""

        # The faculty dictionary
        self.faculty = faculty

        # The root of the Engineering tree
        self.root = root

        # Create a lowercase lookup dictionary for case-insensitive searches
        self.name_lookup = {
            last_name.lower(): last_name
            for last_name in self.faculty
        }

        # The screen to draw things on
        self.screen = pygame.display.set_mode(
            (
                Preferences.SCREEN_WIDTH,
                Preferences.SCREEN_HEIGHT
            )
        )

        pygame.display.set_caption("Engineering Faculty Explorer")

        # Fonts used by the extra-credit panels
        pygame.font.init()
        self.dashboard_title_font = pygame.font.Font(None, 24)
        self.dashboard_font = pygame.font.Font(None, 18)
        self.profile_title_font = pygame.font.Font(None, 24)
        self.profile_font = pygame.font.Font(None, 19)

        # Cache images so they are not loaded repeatedly
        self.image_cache = {}

        # Faculty statistics calculated from the tree
        self.statistics = self.calculate_statistics()

        # Animated search information
        self.search_path = []
        self.visible_path_length = 0
        self.last_animation_time = 0

        # Search result information
        self.selected_professor = None
        self.search_message = ""


    def load_image(self, node):
        """Load and resize the image belonging to a professor node."""

        # Return the cached image if it was already loaded
        if node.name in self.image_cache:
            return self.image_cache[node.name]

        image = None

        if node.data:
            try:
                path = node.data.headshot
                image = pygame.image.load(path).convert_alpha()

                # Rescale the image to the correct height
                img_x, img_y = image.get_size()
                scale = img_y / Preferences.ICON_SIZE

                scaled_width = max(1, int(img_x / scale))

                image = pygame.transform.smoothscale(
                    image,
                    (
                        scaled_width,
                        Preferences.ICON_SIZE
                    )
                )

            except (FileNotFoundError, pygame.error):
                image = None

        # Save the result, including None, in the cache
        self.image_cache[node.name] = image

        return image


    def draw_node(
        self,
        node,
        x,
        y,
        highlighted=False,
        current=False
    ):
        """Draw a tree node and optionally highlight it."""

        image = self.load_image(node)

        label_y = y + Preferences.ICON_SIZE // 2

        if image is not None:
            label_y = y + Preferences.ICON_SIZE

        label = Preferences.LABEL_FONT.render(
            node.name,
            True,
            Preferences.TEXT_FONT_COLOR
        )

        # Draw an outline around nodes included in the search path
        if highlighted:
            left = min(
                x - Preferences.ICON_SIZE // 2 - 10,
                x - label.get_width() // 2 - 10
            )

            right = max(
                x + Preferences.ICON_SIZE // 2 + 10,
                x + label.get_width() // 2 + 10
            )

            top = y - 10
            bottom = label_y + label.get_height() + 10

            highlight_rect = pygame.Rect(
                int(left),
                int(top),
                int(right - left),
                int(bottom - top)
            )

            color = (
                self.CURRENT_NODE_COLOR
                if current
                else self.PATH_COLOR
            )

            width = 5 if current else 3

            pygame.draw.rect(
                self.screen,
                color,
                highlight_rect,
                width,
                border_radius=12
            )

        # Draw the professor image
        if image is not None:
            self.screen.blit(
                image,
                (
                    int(x - image.get_width() // 2),
                    int(y)
                )
            )

        # Draw the node name
        self.screen.blit(
            label,
            (
                int(x - label.get_width() // 2),
                int(label_y)
            )
        )


    def draw_edge(
        self,
        parent_x,
        parent_y,
        child_x,
        child_y,
        highlighted=False
    ):
        """Draw an edge between a parent node and child node."""

        start = (
            int(parent_x),
            int(parent_y + Preferences.ICON_SIZE)
        )

        end = (
            int(child_x),
            int(child_y)
        )

        if highlighted:
            color = self.PATH_COLOR
            width = 5
        else:
            color = Preferences.EDGE_LINE_COLOR
            width = 2

        pygame.draw.line(
            self.screen,
            color,
            start,
            end,
            width
        )


    def draw_tree(self, node, x, y, spacing):
        """Recursively draw the faculty tree using pre-order traversal."""

        active_path = self.search_path[:self.visible_path_length]

        node_is_highlighted = node in active_path

        current_node = (
            len(active_path) > 0
            and node is active_path[-1]
        )

        self.draw_node(
            node,
            x,
            y,
            node_is_highlighted,
            current_node
        )

        num_children = len(node.children)

        # Stop when the node has no children
        if num_children == 0:
            return

        child_y = y + Preferences.LEVEL_GAP
        start_x = x - spacing * (num_children - 1) / 2

        for i, child in enumerate(node.children):
            child_x = start_x + i * spacing

            # Highlight an edge only when both nodes belong to the path
            edge_is_highlighted = (
                node in active_path
                and child in active_path
            )

            self.draw_edge(
                x,
                y,
                child_x,
                child_y,
                edge_is_highlighted
            )

            self.draw_tree(
                child,
                child_x,
                child_y,
                spacing / num_children
            )


    def count_faculty_nodes(self, node):
        """Recursively count faculty nodes below the given node."""

        # Faculty TreeNodes contain a Professor object as data
        if node.data is not None:
            return 1

        total = 0

        for child in node.children:
            total += self.count_faculty_nodes(child)

        return total


    def calculate_statistics(self):
        """Calculate total faculty and faculty counts for each program."""

        program_counts = {}
        total_faculty = 0

        for program_node in self.root.children:
            count = self.count_faculty_nodes(program_node)

            program_counts[program_node.name] = count
            total_faculty += count

        return {
            "total": total_faculty,
            "programs": program_counts
        }


    def draw_statistics_dashboard(self):
        """Draw a compact faculty statistics dashboard in the top-left corner."""

        panel_x = 15
        panel_y = 15
        panel_width = 235
        panel_height = 132

        panel_rect = pygame.Rect(
            panel_x,
            panel_y,
            panel_width,
            panel_height
        )

        pygame.draw.rect(
            self.screen,
            self.PANEL_COLOR,
            panel_rect,
            border_radius=10
        )

        pygame.draw.rect(
            self.screen,
            self.PANEL_BORDER_COLOR,
            panel_rect,
            2,
            border_radius=10
        )

        title = self.dashboard_title_font.render(
            "Faculty Statistics",
            True,
            self.PANEL_TEXT_COLOR
        )

        self.screen.blit(
            title,
            (panel_x + 10, panel_y + 7)
        )

        total_text = self.dashboard_font.render(
            f"Total faculty: {self.statistics['total']}",
            True,
            self.PANEL_TEXT_COLOR
        )

        self.screen.blit(
            total_text,
            (panel_x + 10, panel_y + 31)
        )

        program_counts = self.statistics["programs"]

        maximum_count = max(
            program_counts.values(),
            default=1
        )

        row_y = panel_y + 51
        max_bar_width = 75

        for index, (program, count) in enumerate(
            program_counts.items()
        ):
            program_label = self.dashboard_font.render(
                program,
                True,
                self.PANEL_TEXT_COLOR
            )

            self.screen.blit(
                program_label,
                (panel_x + 10, row_y)
            )

            bar_width = int(
                max_bar_width * count / maximum_count
            )

            bar_rect = pygame.Rect(
                panel_x + 88,
                row_y + 2,
                bar_width,
                12
            )

            color = self.BAR_COLORS[
                index % len(self.BAR_COLORS)
            ]

            pygame.draw.rect(
                self.screen,
                color,
                bar_rect,
                border_radius=3
            )

            count_label = self.dashboard_font.render(
                str(count),
                True,
                self.PANEL_TEXT_COLOR
            )

            self.screen.blit(
                count_label,
                (panel_x + 190, row_y)
            )

            row_y += 18


    def build_search_path(self, node):
        """Return the path from the root to the given node."""

        path = []
        current_node = node

        # Follow parent references from the professor to the root
        while current_node is not None:
            path.append(current_node)
            current_node = current_node.parent

        # Reverse it so the path begins at the root
        path.reverse()

        return path


    def start_search(self, user_text):
        """Find a professor and begin animating the tree search path."""

        search_name = user_text.strip()

        if search_name == "":
            self.selected_professor = None
            self.search_path = []
            self.visible_path_length = 0
            self.search_message = "Please enter a last name."
            return

        # Find the correctly capitalized dictionary key
        last_name = self.name_lookup.get(search_name.lower())

        if last_name is None:
            self.selected_professor = None
            self.search_path = []
            self.visible_path_length = 0
            self.search_message = f"No record for {search_name}"
            return

        professor = self.faculty.get(last_name)
        professor_node = self.root.find(last_name)

        if professor is None or professor_node is None:
            self.selected_professor = None
            self.search_path = []
            self.visible_path_length = 0
            self.search_message = f"No record for {search_name}"
            return

        self.selected_professor = professor
        self.search_path = self.build_search_path(professor_node)

        # Begin by highlighting the root
        self.visible_path_length = 1
        self.last_animation_time = pygame.time.get_ticks()
        self.search_message = ""


    def update_search_animation(self):
        """Reveal one additional search-path node after each delay."""

        if not self.search_path:
            return

        if self.visible_path_length >= len(self.search_path):
            return

        current_time = pygame.time.get_ticks()

        if (
            current_time - self.last_animation_time
            >= self.ANIMATION_DELAY_MS
        ):
            self.visible_path_length += 1
            self.last_animation_time = current_time


    def draw_search_result(self):
        """Draw the search result in a compact panel in the top-right corner."""

        if (
            self.selected_professor is None
            and self.search_message == ""
        ):
            return

        panel_width = 340
        panel_height = 125

        panel_x = Preferences.SCREEN_WIDTH - panel_width - 15
        panel_y = 15

        panel_rect = pygame.Rect(
            panel_x,
            panel_y,
            panel_width,
            panel_height
        )

        pygame.draw.rect(
            self.screen,
            self.PANEL_COLOR,
            panel_rect,
            border_radius=10
        )

        border_color = (
            self.PATH_COLOR
            if self.selected_professor is not None
            else self.PANEL_BORDER_COLOR
        )

        pygame.draw.rect(
            self.screen,
            border_color,
            panel_rect,
            2,
            border_radius=10
        )

        # Invalid search
        if self.selected_professor is None:
            title = self.profile_title_font.render(
                "Search Result",
                True,
                self.PANEL_TEXT_COLOR
            )

            message = self.profile_font.render(
                self.search_message,
                True,
                self.PANEL_TEXT_COLOR
            )

            self.screen.blit(
                title,
                (panel_x + 12, panel_y + 9)
            )

            self.screen.blit(
                message,
                (panel_x + 12, panel_y + 42)
            )

            return

        # Search animation is still running
        if self.visible_path_length < len(self.search_path):
            title = self.profile_title_font.render(
                "Searching the faculty tree...",
                True,
                self.PANEL_TEXT_COLOR
            )

            current_node = self.search_path[
                self.visible_path_length - 1
            ]

            progress = self.profile_font.render(
                (
                    f"Current node: {current_node.name} "
                    f"({self.visible_path_length}/"
                    f"{len(self.search_path)})"
                ),
                True,
                self.PANEL_TEXT_COLOR
            )

            self.screen.blit(
                title,
                (panel_x + 12, panel_y + 9)
            )

            self.screen.blit(
                progress,
                (panel_x + 12, panel_y + 43)
            )

            return

        # Search is complete
        professor = self.selected_professor

        title = self.profile_title_font.render(
            f"{professor.first_name} {professor.last_name}",
            True,
            self.PANEL_TEXT_COLOR
        )

        information = [
            f"Rank: {professor.rank.value} Professor",
            f"Program: {professor.program.value} Engineering",
            f"Office: {professor.office}"
        ]

        self.screen.blit(
            title,
            (panel_x + 12, panel_y + 8)
        )

        text_y = panel_y + 37

        for line in information:
            text_surface = self.profile_font.render(
                line,
                True,
                self.PANEL_TEXT_COLOR
            )

            self.screen.blit(
                text_surface,
                (panel_x + 12, text_y)
            )

            text_y += 22

    def draw_input_box(self, input_rect, user_text=""):
        """Draw the text input box and its current text."""

        pygame.draw.rect(
            self.screen,
            Preferences.INPUT_BOX_COLOR,
            input_rect
        )

        text_surface = Preferences.LABEL_FONT.render(
            user_text,
            True,
            Preferences.TEXT_FONT_COLOR
        )

        self.screen.blit(
            text_surface,
            (
                input_rect.x + Preferences.TEXT_PADDING,
                input_rect.y + Preferences.TEXT_PADDING
            )
        )


    def draw_screen(self, input_rect, user_text=""):
        """Clear and redraw the complete visualizer screen."""

        self.screen.fill(Preferences.BACKGROUND_COLOR)

        # Draw the tree and any active highlighted path
        self.draw_tree(
            self.root,
            Preferences.SCREEN_WIDTH // 2,
            Preferences.SCREEN_HEIGHT // 10,
            Preferences.SCREEN_WIDTH * 0.23
        )

        # Draw the two extra-credit features
        self.draw_statistics_dashboard()
        self.draw_search_result()

        input_prompt1 = Preferences.PROMPT_FONT.render(
            "Type the last name of the faculty",
            True,
            Preferences.TEXT_FONT_COLOR
        )

        self.screen.blit(
            input_prompt1,
            (
                int(Preferences.SCREEN_WIDTH * 0.3),
                int(Preferences.SCREEN_HEIGHT * 0.9)
            )
        )

        input_prompt2 = Preferences.PROMPT_FONT.render(
            "you would like to look up:",
            True,
            Preferences.TEXT_FONT_COLOR
        )

        self.screen.blit(
            input_prompt2,
            (
                int(Preferences.SCREEN_WIDTH * 0.3),
                int(
                    Preferences.SCREEN_HEIGHT * 0.9
                    + Preferences.PROMPT_FONT_SIZE * 0.75
                )
            )
        )

        self.draw_input_box(input_rect, user_text)


    def show_info(self, user_text):
        """Start a search for the requested professor."""

        self.start_search(user_text)


    def run(self):
        """Run the visualizer and process keyboard input."""

        clock = pygame.time.Clock()
        running = True
        user_text = ""

        input_rect = pygame.Rect(
            Preferences.SCREEN_WIDTH // 2,
            int(Preferences.SCREEN_HEIGHT * 0.9),
            Preferences.INPUT_BOX_WIDTH,
            Preferences.INPUT_BOX_HEIGHT
        )

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        user_text = user_text[:-1]

                    elif event.key == pygame.K_RETURN:
                        self.show_info(user_text)
                        user_text = ""

                    elif event.unicode.isprintable():
                        user_text += event.unicode

            # Update the highlighted path
            self.update_search_animation()

            # Redraw the screen every frame
            self.draw_screen(input_rect, user_text)

            pygame.display.flip()
            clock.tick(Preferences.SLEEP_TIME)

        pygame.quit()