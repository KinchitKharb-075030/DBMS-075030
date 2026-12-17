# Data – Assignment 1: MediCare Appointment Management System

## 1. Overview
The dataset describes a clinic's patient, doctor and appointment records. It has 40 patients, 15 doctors and 150 appointments. The three collections are linked through patient and doctor IDs.

## 2. Data Collection
This is sample data created for this assignment and does not belong to real patients. A Python script (`generate_dataset.py`, random seed 42) generates the records from the doctor and patient lists in the `seed` folder, following the rules below.

## 3. Generation Rules
- Appointment dates run from July 2026 to January 2027, with no Sundays.
- Past visits are Completed or Cancelled; later ones are Scheduled or Cancelled.
- The fee equals the doctor's consultation fee, and the reason matches the specialization.
- No doctor or patient has two appointments in the same slot.
- Patients under 16 see only a Pediatrician, ENT specialist or Dermatologist.
- Errors were added on purpose to demonstrate cleaning.

## 4. Database Collections
| Collection | Records | One document represents | Purpose |
|---|---:|---|---|
| Patients | 40 | One patient | Personal and contact details |
| Doctor | 15 | One doctor | Specialization, experience and fee |
| Appointments | 150 | One visit | Links a patient with a doctor |

## 5. Purpose of the Dataset
To practise modelling relationships, cleaning data and answering questions such as which appointments are upcoming and how much each doctor earned from completed visits.

## 6. Database Information
Database `MediCareDB`. `raw` holds the CSV files with errors (153 appointment rows); `cleaned` holds JSON with the same cleaning rules applied by script.

## 7. Expected Outcome
After import and cleaning: 40 patients, 15 doctors and 150 appointments with no broken references.
