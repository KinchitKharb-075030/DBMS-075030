# Relationship Model
## MediCare Appointment Management System

## Introduction
Appointments connect patients and doctors. One patient and one doctor can each have many appointments.

## Details
```mermaid
erDiagram
    PATIENTS ||--o{ APPOINTMENTS : books
    DOCTOR ||--o{ APPOINTMENTS : attends
```

Sample document:

```json
{"_id": "A001", "patientId": "P035", "doctorId": "D11", "appointmentDateTime": "2026-07-01T11:00:00Z", "reason": "Joint stiffness", "status": "Completed", "fee": 700}
```

Patients and doctors are **referenced** by ID because each can have many appointments, and embedding would repeat their details. No sub-documents are embedded. The fee is stored per appointment so past records stay unchanged if a doctor's fee changes.

## Conclusion
Referencing avoids repeated details, and `$lookup` joins them when names are needed.
