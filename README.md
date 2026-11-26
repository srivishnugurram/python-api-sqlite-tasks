\# Python API, SQLite and CSV Tasks



Assignment 1 for the AccuKnox AI Security Engineer Trainee role.



\## Setup

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt



\## Tasks

1\. task1\_books.py: fetches books from the Open Library API, stores them in SQLite (books.db) and prints them.

2\. task2\_scores.py: fetches student scores from a local API, prints the average and saves a bar chart (scores\_chart.png). Start the API first with `python mock\_api.py`, then run the script in a second terminal.

3\. task3\_csv\_import.py: reads users.csv, validates rows and inserts them into SQLite (users.db).



\## Assumptions

\- Open Library is used as the books API.

\- No public student scores API exists, so mock\_api.py (Flask) serves sample scores.

\- users.csv has name and email columns. Email is unique. Duplicates and invalid rows are skipped and counted.

\- Requests use a 10 second timeout, and all SQL uses parameterized queries.



\## Screenshots

See the screenshots folder.

