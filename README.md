# Contact Book

A local, dependency-free Python 3.8+ command-line contact book. Add, view, or delete a contact from the menu:

```sh
python3 contact_book.py
```

The program saves names and phone numbers in `contacts.json` in the working directory. Keep that file private: storage is local plaintext, and the file is ignored by Git. If the file cannot be read or is malformed, the program stops without modifying it. Back up the file before repairing it.

Run the end-to-end CLI tests with `python3 -m unittest -v`.
