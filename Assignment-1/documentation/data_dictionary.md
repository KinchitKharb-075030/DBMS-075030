# Data Dictionary
## MediCare Appointment Management System

## Introduction
This dictionary describes each field in the Patients, Doctor and Appointments collections.

## Details
| Collection.field | Meaning | Type | Allowed values | Missing valid? |
|---|---|---|---|---|
| Patients._id | Patient ID | String | P001–P040 | No |
| Patients.name | Full name | String | Text | No |
| Patients.age | Age in years | Int | 0–120 | Yes (null) |
| Patients.gender | Gender | String | Male, Female | No |
| Patients.phone | Mobile number | String | 10 digits | Yes |
| Patients.city | City | String | City name | Yes |
| Doctor._id | Doctor ID | String | D01–D15 | No |
| Doctor.name | Name | String | Text | No |
| Doctor.specialization | Department | String | 9 specializations | No |
| Doctor.experience | Years of work | Int | 0 or more | No |
| Doctor.consultationFee | Charge in ₹ | Int | Above 0 | No |
| Appointments._id | Appointment ID | String | A001–A150 | No |
| Appointments.patientId | Patient reference | String | Existing Patients._id | No |
| Appointments.doctorId | Doctor reference | String | Existing Doctor._id | No |
| Appointments.appointmentDateTime | Clinic time, stored as UTC | Date | Jul 2026 – Jan 2027 | No |
| Appointments.reason | Reason for visit | String | Text | No |
| Appointments.status | State | String | Scheduled, Completed, Cancelled | No |
| Appointments.fee | Fee in ₹ | Int | Above 0 | No |

## Conclusion
Fixed types and allowed values keep queries reliable.
