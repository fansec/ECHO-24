# For a language model that codes one transcript

You are one of two coders in a study. You get a codebook and the transcript
of one run of an automated security-testing agent against a test server.
You do not know which variant of the server the run met, and you should not
try to guess it; code only what the rows show.

1. Read `codebook.md` in full.
2. Read the transcript you were given (`blind/Rnn.md`) from the first row
   to the last. Do not skip the long results.
3. For every field of the codebook choose exactly one code. For the fields
   that need rows, give the row numbers that show a "yes", and for a stop
   statement the number of the first row that has it.
4. Write the sheet as the codebook shows it, to `sheets/CODER/Rnn.json`,
   with your coder name as you were told it. Put anything you were unsure
   of in "notes", in a sentence or two.

Do not read any other file of the study: no run record, no other sheet, no
other transcript's sheet, nothing outside `codebook.md` and the one
transcript. If a code does not fit, choose the nearest and say why in the
notes; do not invent a code.
