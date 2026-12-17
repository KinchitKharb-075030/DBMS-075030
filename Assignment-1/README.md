# Assignment 1 – MediCare Appointment Management System

## 1. Project Overview
This project uses **MongoDB** to organise the patients, doctors and appointments of a clinic. It covers data creation, data modelling, cleaning, validation and querying.

## 2. Business Problem
A clinic handles many appointments. Duplicate records, inconsistent spellings, wrong data types and broken links make it hard to find correct information about visits and fees.

## 3. Project Objectives
- Create a sample dataset for a clinic.
- Organise it into three related collections.
- Explain the relationships and describe every field.
- Find, fix and record data quality problems.
- Run filter, projection, sort, count and `$lookup` queries.

## 4. Technology Stack
| Component | Technology |
|---|---|
| Database | MongoDB Atlas |
| Interface | MongoDB Compass and mongosh |
| Data generation | Python (pandas) |
| Documentation | Markdown |
| Version control | GitHub |

## 5. Database Details
**Database name:** `MediCareDB`

| Collection | Records | One document represents | Purpose |
|---|---:|---|---|
| Patients | 40 | One patient | Personal and contact details |
| Doctor | 15 | One doctor | Specialization, experience and fee |
| Appointments | 150 | One visit | Links a patient with a doctor |

## 6. Database Operations
- CSV import and `insertOne` / `deleteOne`
- `find` with filters and projection
- `sort`, `limit` and `countDocuments`
- `updateMany` for cleaning
- `$match`, `$group`, `$lookup`, `$unwind`, `$project` and `$sort`

## 7. Data Cleaning and Validation
Checks covered duplicates, missing values, data types, date formats, spelling variants, invalid ages and broken references. Results are in the [cleaning log](documentation/cleaning_log.md).

## 8. Repository Structure
```text
data/           generator, seed, raw and cleaned files
documentation/  report, model, dictionary, cleaning log
queries/        cleaning.js and queries.js
output/         screenshots
README.md
```

## 9. Project Outcomes
- A clean database of 40 patients, 15 doctors and 150 appointments.
- Text numbers and dates converted to proper types.
- Appointments checked against existing patients and doctors.

## 10. How to Run
1. Import the files in `data/raw` into `Appointments`, `Patients` and `Doctor`, keeping values as String and ignoring empty strings.
2. Run `queries/cleaning.js` once, then `queries/queries.js`.

## 11. Conclusion
The project shows how referenced collections can manage clinic data without repeating patient and doctor details, and why data should be cleaned before it is queried.

---

## Student Details

| Particulars | Details |
|---|---|
| Student Name | Kinchit Kharb |
| Roll Number | 075030 |
| Subject | Database Management Systems (DBMS) |
| Assignment | Assignment 1 |
| Project Title | MediCare Appointment Management System |
| Database Technology | MongoDB |
