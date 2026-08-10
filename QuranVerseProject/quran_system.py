"""
Author: Mousa Almajdoubeh
Last updated: July 28, 2026
Description: Loads Quran verses and manages saved user bookmarks.
"""

import json
from pathlib import Path


class QuranSystem:
    """Store Quran verses and manage searching and bookmarks."""

    def __init__(self):
        """Initialize the verse and bookmark dictionaries."""

        # Stores every Quran verse.
        # Key: (Surah number, Ayah number)
        # Value: dictionary containing the verse information
        self.verses = {}

        # Stores verses bookmarked by the user.
        # It uses the same key and value format as self.verses.
        self.bookmarks = {}

        # Locate the project and data folders.
        self.project_folder = Path(__file__).resolve().parent
        self.data_folder = self.project_folder / "data"

        # Make sure the data folder exists.
        self.data_folder.mkdir(parents=True, exist_ok=True)

        self.data_file = self.data_folder / "quran_en.json"
        self.bookmarks_file = self.data_folder / "bookmarks.json"

        # Load the Quran before loading saved bookmarks.
        self.load_quran()
        self.load_bookmarks()

    def load_quran(self):
        """Load Quran verses from the JSON file into a dictionary."""

        self.verses.clear()

        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                quran_data = json.load(file)

            for surah in quran_data:
                surah_number = surah["id"]

                for ayah in surah["verses"]:
                    ayah_number = ayah["id"]

                    # Create a unique key, such as (2, 255).
                    verse_key = (surah_number, ayah_number)

                    self.verses[verse_key] = {
                        "surah_number": surah_number,
                        "surah_name_arabic": surah["name"],
                        "surah_name_english": surah["transliteration"],
                        "surah_translation": surah["translation"],
                        "revelation_type": surah["type"],
                        "ayah_number": ayah_number,
                        "arabic_text": ayah["text"],
                        "english_translation": ayah["translation"]
                    }

        except FileNotFoundError:
            print("Error: The Quran dataset could not be found.")

        except json.JSONDecodeError:
            print("Error: The Quran dataset is not valid JSON.")

        except (KeyError, TypeError):
            print("Error: The Quran dataset has an unexpected format.")

        except OSError:
            print("Error: The Quran dataset could not be opened.")

    def load_bookmarks(self):
        """Load previously saved bookmarks from a JSON file."""

        self.bookmarks.clear()

        # A missing bookmark file is normal for a new user.
        if not self.bookmarks_file.exists():
            return

        try:
            with open(
                self.bookmarks_file,
                "r",
                encoding="utf-8"
            ) as file:
                bookmark_data = json.load(file)

            for item in bookmark_data:
                verse_key = (
                    item["surah_number"],
                    item["ayah_number"]
                )

                # Only load bookmarks that refer to real verses.
                if verse_key in self.verses:
                    self.bookmarks[verse_key] = self.verses[verse_key]

        except (json.JSONDecodeError, KeyError, TypeError, OSError):
            print("Warning: The bookmark file could not be read.")
            self.bookmarks.clear()

    def save_bookmarks(self):
        """Save all current bookmarks to a JSON file."""

        bookmark_data = []

        for verse_key in sorted(self.bookmarks):
            bookmark_data.append(
                {
                    "surah_number": verse_key[0],
                    "ayah_number": verse_key[1]
                }
            )

        try:
            with open(
                self.bookmarks_file,
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    bookmark_data,
                    file,
                    indent=4
                )

        except OSError:
            print("Error: The bookmarks could not be saved.")

    #####################
    # Search Operations #
    #####################

    def find_verse(self, surah_number, ayah_number):
        """Find a verse using its Surah and Ayah numbers."""

        verse_key = (surah_number, ayah_number)

        # Dictionary get returns None when the verse does not exist.
        return self.verses.get(verse_key)

    def search_by_keyword(self, keyword):
        """Return verses containing a keyword in the English translation."""

        matching_verses = []
        keyword = keyword.strip().casefold()

        if keyword == "":
            return matching_verses

        # Traverse every verse and check its English translation.
        for verse in self.verses.values():
            translation = verse["english_translation"].casefold()

            if keyword in translation:
                matching_verses.append(verse)

        return matching_verses

    ####################
    # Insert Operation #
    ####################

    def add_bookmark(self, surah_number, ayah_number):
        """Insert a Quran verse into the bookmark dictionary."""

        verse_key = (surah_number, ayah_number)
        verse = self.verses.get(verse_key)

        # The requested verse does not exist.
        if verse is None:
            return "not_found"

        # Do not insert the same bookmark twice.
        if verse_key in self.bookmarks:
            return "already_exists"

        self.bookmarks[verse_key] = verse
        self.save_bookmarks()

        return "added"

    ######################
    # Traverse Operation #
    ######################

    def get_all_bookmarks(self):
        """Return all bookmarks in Surah and Ayah order."""

        bookmark_list = []

        # Traverse the bookmark keys in sorted order.
        for verse_key in sorted(self.bookmarks):
            bookmark_list.append(self.bookmarks[verse_key])

        return bookmark_list

    ####################
    # Delete Operation #
    ####################

    def delete_bookmark(self, surah_number, ayah_number):
        """Delete a verse from the bookmark dictionary."""

        verse_key = (surah_number, ayah_number)

        if verse_key not in self.bookmarks:
            return False

        del self.bookmarks[verse_key]
        self.save_bookmarks()

        return True