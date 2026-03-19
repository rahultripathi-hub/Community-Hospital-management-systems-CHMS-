# CHMS — Entity Relationship Diagram

This diagram renders automatically on GitHub. For a visual version, open [`er_diagram.html`](er_diagram.html).

```mermaid
erDiagram
    Patients {
        int patient_id PK
        varchar name
        int age
        enum gender
        varchar contact_info
        date admission_date
        date discharge_date
    }

    Departments {
        int department_id PK
        varchar name
        int head_doctor_id FK
    }

    Doctors {
        int doctor_id PK
        varchar name
        varchar specialization
        int department_id FK
    }

    Rooms {
        int room_id PK
        enum room_type
        int capacity
        enum availability_status
    }

    Staff {
        int staff_id PK
        varchar name
        enum role
        int department_id FK
    }

    Appointments {
        int appointment_id PK
        int patient_id FK
        int doctor_id FK
        datetime appointment_date
        enum status
    }

    Treatments {
        int treatment_id PK
        int patient_id FK
        int doctor_id FK
        varchar treatment_type
        datetime treatment_date
        varchar outcome
    }

    EMR {
        int emr_id PK
        int patient_id FK
        int doctor_id FK
        int treatment_id FK
        text diagnosis
        text prescriptions
        text lab_results
        text notes
        datetime record_date
    }

    LabTests {
        int labtest_id PK
        int patient_id FK
        int doctor_id FK
        varchar test_type
        datetime test_date
        text results
    }

    Medications {
        int medication_id PK
        int patient_id FK
        varchar drug_name
        varchar dosage
        varchar frequency
        date start_date
        date end_date
    }

    Allergies {
        int allergy_id PK
        int patient_id FK
        varchar allergen
        enum severity
        text notes
    }

    Billing {
        int bill_id PK
        int patient_id FK
        decimal amount
        enum payment_status
        date billing_date
    }

    Payments {
        int payment_id PK
        int bill_id FK
        enum payment_method
        datetime transaction_date
    }

    Insurance {
        int insurance_id PK
        int patient_id FK
        varchar provider_name
        varchar policy_number
        text coverage_details
    }

    Feedback {
        int feedback_id PK
        int patient_id FK
        int doctor_id FK
        int rating
        text comments
        date date
    }

    AuditLogs {
        int log_id PK
        int user_id
        varchar action
        datetime timestamp
    }

    %% Relationships
    Patients ||--o{ Appointments : "schedules"
    Doctors  ||--o{ Appointments : "attends"

    Patients ||--o{ Treatments : "receives"
    Doctors  ||--o{ Treatments : "performs"

    Patients ||--o{ EMR : "has"
    Doctors  ||--o{ EMR : "records"
    Treatments ||--o{ EMR : "documented in"

    Patients ||--o{ LabTests : "undergoes"
    Doctors  ||--o{ LabTests : "orders"

    Patients ||--o{ Medications : "prescribed"
    Patients ||--o{ Allergies : "has"
    Patients ||--o{ Billing : "billed"
    Patients ||--o{ Insurance : "covered by"
    Patients ||--o{ Feedback : "submits"

    Billing  ||--o{ Payments : "settled by"

    Doctors  ||--o{ Feedback : "receives"
    Doctors  }o--|| Departments : "belongs to"
    Staff    }o--|| Departments : "assigned to"
    Departments }o--o| Doctors : "headed by"
```
