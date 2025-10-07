What is this project?

This project is a File Integrity Checker.
Its main purpose is to keep your important files safe and make sure they haven’t been changed, deleted, or tampered with.

It works on a simple concept called hashing (we’ll explain below). You can use it to:

Track if important files are modified by mistake or by someone else

Keep a record of original file contents

Detect if files are added, removed, or changed in a folder

Why do we need this?

Sometimes files get changed accidentally or maliciously. Examples:

A document gets edited by mistake

A photo gets overwritten

A file gets infected by malware

This tool helps you detect any changes so you can take action immediately.

How does it work? (Concept of Hashes)
1️⃣ What is a hash?

A hash is like a digital fingerprint for a file.

Every file has a unique hash based on its content.

Even if one letter changes in a file, its hash changes completely.

Example:

Original file hash: a591a6d40bf420404a011733cfb7b190...
Changed file hash: b1d5a7e1a4f7c28e3f72b5cde6d02adc...

2️⃣ How the checker uses hashes

The program reads your file.

It calculates the file’s hash using SHA-256 (a strong hash algorithm).

The hash is saved in a record (hash_record.json).

Later, when you check the file again:

If the hash is the same, the file is unchanged ✅

If the hash is different, the file has been modified ❌

This way, the program can detect even tiny changes in your files.

3️⃣ Folder Checking

You can check a whole folder at once.

The program detects:

✅ Unchanged files

➕ Added files

❌ Modified files

➖ Removed files

You also have the option to store full paths for precise tracking or just file names for privacy.

How this protects your files

By keeping a baseline record of hashes, you can detect unauthorized or accidental changes.

You can compare files over time to ensure important files remain intact.

It does not modify files; it only reads them and records hashes.

Hashes cannot be reversed into the original file, so the record is safe and secure.

Who can use this project?

Students and professionals who want to track important files

Small businesses or individuals who want file integrity monitoring

Anyone who wants a simple and safe way to check if files are tampered with

Key Concepts to Understand

Hashing – converting file content into a unique code.

SHA-256 – a strong hashing algorithm used to create secure fingerprints.

File Integrity – knowing that your files haven’t been altered.

Record Keeping – storing hashes in a safe file (hash_record.json).

Privacy – optional full path or file name storage.

How to Use

Run the Python program (file_integrity_checker.py).

Use the GUI to select a file or a folder.

The program will scan files and show a log of added, removed, modified, and unchanged files.

Use the Reset Hashes button to clear old records if needed.

Benefits

Easy to use with a GUI

Detects changes in important files automatically

Safe to share or backup hash records

Works for single files or entire folders
