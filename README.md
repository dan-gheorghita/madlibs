# MadLibs.py

This Python script implements a **Mad Libs-style story generator**. Here's what it does:

1. **Reads a template** from `blueprint.txt`, which contains placeholders marked as `ADJECTIVE`, `NOUN`, `ADVERB`, or `VERB`.
2. **Iterates through each placeholder type** and repeatedly prompts the user to supply a word of that part of speech, replacing one occurrence at a time until all instances of that type are filled.
3. **Constructs prompts** with correct grammar (`"Enter an adjective:"` vs `"Enter a noun:"`), using the `pyinputplus` library to collect user input.
4. **Prints the completed story** to the console and **writes it to `generated.txt`**.
5. **Closes both input/output files**.

In short: it fills in a template's blanks interactively and saves the resulting humorous/whimsical story to a file.