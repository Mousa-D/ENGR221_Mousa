"""
Author: Mousa Almajdoubeh
Last updated: July 28, 2026
Description: Runs the Quran Verse Search and Bookmark System.
"""

from quran_system import QuranSystem


def display_verse(verse):
    """Display the information for one Quran verse."""

    print()
    print("----------------------------------------")
    print(
        f"Surah {verse['surah_number']}: "
        f"{verse['surah_name_english']}"
    )
    print(f"Ayah: {verse['ayah_number']}")
    print()
    print("Arabic:")
    print(verse["arabic_text"])
    print()
    print("English translation:")
    print(verse["english_translation"])
    print("----------------------------------------")


def get_verse_reference():
    """Ask for and validate a Surah number and Ayah number."""

    try:
        surah_number = int(input("Enter the Surah number: "))
        ayah_number = int(input("Enter the Ayah number: "))

    except ValueError:
        print("Invalid input. Please enter whole numbers only.")
        return None

    if surah_number < 1 or surah_number > 114:
        print("Invalid Surah number. Please enter a number from 1 to 114.")
        return None

    if ayah_number < 1:
        print("Invalid Ayah number. Please enter a positive number.")
        return None

    return surah_number, ayah_number


def search_by_number(quran_system):
    """Ask for a Surah and Ayah number and display the verse."""

    verse_reference = get_verse_reference()

    if verse_reference is None:
        return

    surah_number, ayah_number = verse_reference

    verse = quran_system.find_verse(
        surah_number,
        ayah_number
    )

    if verse is None:
        print("That Surah and Ayah combination was not found.")
    else:
        display_verse(verse)


def search_by_keyword(quran_system):
    """Ask for a keyword and display matching verses."""

    keyword = input("Enter an English keyword: ").strip()

    if keyword == "":
        print("Please enter a keyword.")
        return

    results = quran_system.search_by_keyword(keyword)

    if not results:
        print(f'No verses containing "{keyword}" were found.')
        return

    print()
    print(f'Found {len(results)} verses containing "{keyword}".')
    print("Displaying the first 10 results:")

    for verse in results[:10]:
        display_verse(verse)

    if len(results) > 10:
        remaining_results = len(results) - 10
        print(
            f"{remaining_results} additional result(s) "
            "were not displayed."
        )


def add_bookmark(quran_system):
    """Ask for a verse and add it to the bookmark dictionary."""

    verse_reference = get_verse_reference()

    if verse_reference is None:
        return

    surah_number, ayah_number = verse_reference

    result = quran_system.add_bookmark(
        surah_number,
        ayah_number
    )

    if result == "not_found":
        print("That Surah and Ayah combination was not found.")

    elif result == "already_exists":
        print("That verse is already bookmarked.")

    else:
        print(
            f"Surah {surah_number}, Ayah {ayah_number} "
            "was added to your bookmarks."
        )


def display_bookmarks(quran_system):
    """Display every verse saved in the bookmark dictionary."""

    bookmarks = quran_system.get_all_bookmarks()

    if not bookmarks:
        print("You do not have any bookmarks yet.")
        return

    print()
    print(f"You have {len(bookmarks)} bookmarked verse(s).")

    for verse in bookmarks:
        display_verse(verse)


def delete_bookmark(quran_system):
    """Ask for a bookmark and delete it."""

    verse_reference = get_verse_reference()

    if verse_reference is None:
        return

    surah_number, ayah_number = verse_reference

    deleted = quran_system.delete_bookmark(
        surah_number,
        ayah_number
    )

    if deleted:
        print(
            f"Surah {surah_number}, Ayah {ayah_number} "
            "was deleted from your bookmarks."
        )
    else:
        print("That verse is not currently bookmarked.")


def display_menu():
    """Display the program's main menu."""

    print()
    print("Quran Verse Search and Bookmark System")
    print("--------------------------------------")
    print("1. Find a verse by Surah and Ayah")
    print("2. Search the English translation by keyword")
    print("3. Add a bookmark")
    print("4. Display all bookmarks")
    print("5. Delete a bookmark")
    print("6. Exit")


def main():
    """Run the Quran Verse Search and Bookmark System."""

    quran_system = QuranSystem()

    if not quran_system.verses:
        print("The Quran dataset could not be loaded.")
        print("The program will now close.")
        return

    print("Quran dataset loaded successfully.")
    print("Number of verses loaded:", len(quran_system.verses))

    try:
        while True:
            display_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                search_by_number(quran_system)

            elif choice == "2":
                search_by_keyword(quran_system)

            elif choice == "3":
                add_bookmark(quran_system)

            elif choice == "4":
                display_bookmarks(quran_system)

            elif choice == "5":
                delete_bookmark(quran_system)

            elif choice == "6":
                print("Thank you for using the Quran Search System.")
                break

            else:
                print(
                    "Invalid choice. "
                    "Please enter a number from 1 to 6."
                )

    except (KeyboardInterrupt, EOFError):
        print()
        print("The Quran Search System was closed safely.")


if __name__ == "__main__":
    main()