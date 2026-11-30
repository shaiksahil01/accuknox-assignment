# Task 3: CSV to SQLite

This script reads names and emails from a CSV file and loads them into a
SQLite database, skipping anything that looks wrong.

## How it works
It opens `users.csv`, trims the spaces, and lowercases each email. A row is
skipped, with a message explaining why, if the name is empty or the email
doesn't look valid. Valid rows go into `users.db`. Email is UNIQUE, so the
same address twice only gets saved once. At the end it prints a summary and
the users now stored in the database.

## Running it
There's nothing to install, since it only uses Python's built-in modules.
```
python main.py
```

## Input format
`users.csv` sits next to `main.py` and starts with a header row:
```
name,email
Asha,asha@example.com
Ravi,ravi@example.com
```

## Assumptions I made
- The first row is a header with `name` and `email` columns.
- The email check is basic (something@something.something). It isn't a
  full verification.
- One email means one user.
- All database queries use `?` placeholders, so the input can't be used
  for SQL injection.
- My test file has one duplicate and one bad email on purpose, so the
  expected result is "Added 3 users, skipped 2".

## Files
- `main.py`: the script
- `users.csv`: sample input
- `users.db`: created on the first run

## Output
Done. Added 3 users, skipped 2.
![CSV to SQLite Output](<Screenshot 2026-11-30 110035.png>)