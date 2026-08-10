Quran Verse Search and Bookmark System

Project Description

The Quran Verse Search and Bookmark System is a Python command-line program that allows users to search Quran verses and save selected verses as bookmarks.

The program loads 6,236 verses from a JSON dataset. Each verse is stored in a Python dictionary using a key made from its Surah number and Ayah number, such as (2, 255).

The original Quran dataset is read-only. Insert and delete operations only affect the user's bookmark collection.

Features

Find a verse by Surah number and Ayah number

Search the English translation using a keyword

Add a verse to bookmarks

Display all saved bookmarks

Delete a bookmark

Save bookmarks between program sessions

Handle invalid menu choices and verse numbers

Exit normally or safely with Control + C

Data Structure

The main data structure is a Python dictionary.

Each Quran verse uses a tuple as its unique key:

(surah_number, ayah_number)

For example:

(2, 255)

The value connected to the key contains information such as:

Surah number

Arabic Surah name

English Surah name

Revelation type

Ayah number

Arabic verse text

English translation

A second dictionary stores the user's bookmarks using the same key format.

Required Operations

Search

The program can search directly by Surah and Ayah number. It can also traverse all English translations to find verses containing a keyword.

Insert

A verse can be inserted into the bookmark dictionary.

Delete

A saved verse can be removed from the bookmark dictionary.

Traverse

The program traverses the bookmark dictionary and displays all saved verses in Surah and Ayah order.

Project Files

QuranVerseProject/
├── data/
│   ├── quran_en.json
│   └── bookmarks.json
├── main.py
├── quran_system.py
└── README.md

main.py

Runs the program, displays the menu, collects user input, validates input, and displays results.

quran_system.py

Contains the QuranSystem class. It loads the dataset, searches verses, manages bookmarks, and saves bookmark information.

data/quran_en.json

Contains the Quran dataset with Arabic verse text, English translations, Surah names, Surah numbers, and Ayah numbers.

data/bookmarks.json

Stores the Surah and Ayah numbers of the user's saved bookmarks. The program creates or updates this file automatically.

Requirements

Python 3

No external Python packages are required

How to Run the Program

Open a terminal and move into the project folder:

cd QuranVerseProject

Run the program:

python3 main.py

On some computers, this command may also work:

python main.py

For the clearest Arabic display on macOS, run the program in the regular Mac Terminal instead of the VS Code integrated terminal.

Program Menu

Quran Verse Search and Bookmark System
--------------------------------------
1. Find a verse by Surah and Ayah
2. Search the English translation by keyword
3. Add a bookmark
4. Display all bookmarks
5. Delete a bookmark
6. Exit

Example Search

To find Ayat al-Kursi:

Enter your choice: 1
Enter the Surah number: 2
Enter the Ayah number: 255

Input Validation

The program checks for:

Menu choices outside the valid range

Letters entered instead of numbers

Surah numbers outside 1 through 114

Ayah numbers below 1

Surah and Ayah combinations that do not exist

Duplicate bookmarks

Attempts to delete a bookmark that is not saved

Missing or damaged JSON files

Time Complexity

Search by Surah and Ayah number: average O(1)

Add a bookmark: average O(1)

Delete a bookmark: average O(1)

Keyword search: O(n)

Display sorted bookmarks: approximately O(b log b)

Here, n is the number of Quran verses and b is the number of saved bookmarks.

Testing

The program was tested for:

Loading all 6,236 verses

Valid and invalid verse searches

Keyword searches with and without matches

Adding bookmarks

Preventing duplicate bookmarks

Displaying bookmarks in order

Deleting bookmarks

Saving bookmarks after closing the program

Invalid menu and number input

Safe Control + C exit

Dataset Source

The Quran data was obtained from the open-source quran-json project:

risan/quran-json on GitHub

Possible Future Improvements

Arabic keyword searching

Personal study notes

Topic labels

Multiple English translations

A graphical user interface

Audio recitation