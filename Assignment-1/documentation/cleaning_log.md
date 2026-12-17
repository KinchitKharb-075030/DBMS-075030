# Cleaning Log
## MediCare Appointment Management System

## Introduction
The raw data contained deliberate errors. It was backed up, checked, cleaned in mongosh and checked again.

## Details
| Problem | Before | Fix | After |
|---|---|---|---|
| Duplicate appointments | 3 of 153 rows | Rejected at import by unique _id (E11000) | 150 documents |
| Lowercase status | 5 | Capitalised | 0 |
| Fee written with Rs | 4 | Text removed, converted to Int | 0 |
| Date as DD/MM/YYYY | 4 | All dates converted to Date | 0 text dates |
| Broken patient ID | 4 | Padded, e.g. P11 to P011 | 0 |
| Specialization spelling or case | 2 | Corrected | 0 |
| Gender variants | 3 | Male or Female | 0 |
| Invalid age (250, -5) | 2 | Set to null | 0 invalid, 2 null |
| Missing phone | 3 | Kept missing, not guessed | 3 |
| Missing city | 2 | Kept missing, not guessed | 2 |

Age, experience and consultation fee were converted from text to numbers. A `$lookup` check found no missing references.

## Conclusion
Fixable errors were corrected. Unknown values were left missing or set to null rather than guessed.
