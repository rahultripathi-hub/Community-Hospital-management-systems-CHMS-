import random
import datetime
from faker import Faker

fake = Faker()

# Record counts
NUM_PATIENTS = 300
NUM_DOCTORS = 50
NUM_DEPARTMENTS = 10
NUM_ROOMS = 30
NUM_STAFF = 100
NUM_APPOINTMENTS = 500
NUM_TREATMENTS = 400
NUM_BILLS = 300
NUM_PAYMENTS = 250
NUM_INSURANCE = 200
NUM_EMR = 400
NUM_LABTESTS = 300
NUM_MEDICATIONS = 300
NUM_ALLERGIES = 150
NUM_FEEDBACK = 200
NUM_AUDITLOGS = 200

print("SET FOREIGN_KEY_CHECKS = 0;")
for table in ["Patients","Departments","Doctors","Rooms","Staff","Appointments","Treatments",
              "Billing","Payments","Insurance","EMR","LabTests","Medications","Allergies",
              "AuditLogs","Feedback"]:
    print(f"TRUNCATE TABLE {table};")
print("SET FOREIGN_KEY_CHECKS = 1;")

# --- Departments ---
departments = []
for i in range(NUM_DEPARTMENTS):
    name = fake.job().replace("'", "''")
    print(f"INSERT INTO Departments (name) VALUES ('{name}');")
    departments.append(i+1)

# --- Doctors ---
doctors = []
for i in range(NUM_DOCTORS):
    dept_id = random.choice(departments)
    name = fake.name().replace("'", "''")
    specialization = fake.job().replace("'", "''")
    print(f"INSERT INTO Doctors (name, specialization, department_id) VALUES ('{name}', '{specialization}', {dept_id});")
    doctors.append(i+1)

# --- Patients ---
patients = []
for i in range(NUM_PATIENTS):
    gender = random.choice(['Male','Female','Other'])
    admission = fake.date_between(start_date='-1y', end_date='today')
    discharge = None if random.random() < 0.5 else admission + datetime.timedelta(days=random.randint(1,15))
    discharge_sql = "NULL" if discharge is None else f"'{discharge}'"
    name = fake.name().replace("'", "''")
    contact = fake.phone_number().replace("'", "''")
    print(f"INSERT INTO Patients (name, age, gender, contact_info, admission_date, discharge_date) VALUES ('{name}', {random.randint(1,90)}, '{gender}', '{contact}', '{admission}', {discharge_sql});")
    patients.append(i+1)

# --- Rooms ---
for i in range(NUM_ROOMS):
    room_type = random.choice(['ICU','General','Private'])
    status = random.choice(['available','occupied','maintenance'])
    print(f"INSERT INTO Rooms (room_type, capacity, availability_status) VALUES ('{room_type}', {random.randint(1,4)}, '{status}');")

# --- Staff ---
for i in range(NUM_STAFF):
    dept_id = random.choice(departments)
    role = random.choice(['nurse','technician','admin','support'])
    name = fake.name().replace("'", "''")
    print(f"INSERT INTO Staff (name, role, department_id) VALUES ('{name}', '{role}', {dept_id});")

# --- Appointments ---
for i in range(NUM_APPOINTMENTS):
    patient_id = random.choice(patients)
    doctor_id = random.choice(doctors)
    status = random.choice(['scheduled','completed','cancelled'])
    print(f"INSERT INTO Appointments (patient_id, doctor_id, appointment_date, status) VALUES ({patient_id}, {doctor_id}, '{fake.date_time_this_year()}', '{status}');")

# --- Treatments ---
treatments = []
for i in range(NUM_TREATMENTS):
    patient_id = random.choice(patients)
    doctor_id = random.choice(doctors)
    treatment_type = fake.word().replace("'", "''")
    outcome = random.choice(['successful','ongoing','failed'])
    print(f"INSERT INTO Treatments (patient_id, doctor_id, treatment_type, treatment_date, outcome) VALUES ({patient_id}, {doctor_id}, '{treatment_type}', '{fake.date_time_this_year()}', '{outcome}');")
    treatments.append(i+1)

# --- Billing ---
bills = []
for i in range(NUM_BILLS):
    patient_id = random.choice(patients)
    status = random.choice(['paid','pending','cancelled'])
    print(f"INSERT INTO Billing (patient_id, amount, payment_status, billing_date) VALUES ({patient_id}, {round(random.uniform(500,5000),2)}, '{status}', '{fake.date_this_year()}');")
    bills.append(i+1)

# --- Payments ---
for i in range(NUM_PAYMENTS):
    bill_id = random.choice(bills)
    method = random.choice(['cash','card','online'])
    print(f"INSERT INTO Payments (bill_id, payment_method, transaction_date) VALUES ({bill_id}, '{method}', '{fake.date_time_this_year()}');")

# --- Insurance ---
for i in range(NUM_INSURANCE):
    patient_id = random.choice(patients)
    provider = fake.company().replace("'", "''")
    policy = fake.bothify(text='??####')
    coverage = fake.text(max_nb_chars=50).replace("'", "''")
    print(f"INSERT INTO Insurance (patient_id, provider_name, policy_number, coverage_details) VALUES ({patient_id}, '{provider}', '{policy}', '{coverage}');")

# --- EMR ---
for i in range(NUM_EMR):
    patient_id = random.choice(patients)
    doctor_id = random.choice(doctors)
    treatment_id = random.choice(treatments)
    diagnosis = fake.sentence().replace("'", "''")
    prescriptions = fake.word().replace("'", "''")
    lab_results = fake.word().replace("'", "''")
    notes = fake.text(max_nb_chars=50).replace("'", "''")
    print(f"INSERT INTO EMR (patient_id, doctor_id, treatment_id, diagnosis, prescriptions, lab_results, notes) VALUES ({patient_id}, {doctor_id}, {treatment_id}, '{diagnosis}', '{prescriptions}', '{lab_results}', '{notes}');")

# --- LabTests ---
for i in range(NUM_LABTESTS):
    patient_id = random.choice(patients)
    doctor_id = random.choice(doctors)
    test_type = fake.word().replace("'", "''")
    results = fake.text(max_nb_chars=50).replace("'", "''")
    print(f"INSERT INTO LabTests (patient_id, doctor_id, test_type, test_date, results) VALUES ({patient_id}, {doctor_id}, '{test_type}', '{fake.date_time_this_year()}', '{results}');")

# --- Medications ---
for i in range(NUM_MEDICATIONS):
    patient_id = random.choice(patients)
    drug = fake.word().replace("'", "''")
    print(f"INSERT INTO Medications (patient_id, drug_name, dosage, frequency, start_date, end_date) VALUES ({patient_id}, '{drug}', '{random.randint(1,3)} tablets', '{random.choice(['daily','weekly'])}', '{fake.date_this_year()}', '{fake.date_this_year()}');")

# --- Allergies ---
for i in range(NUM_ALLERGIES):
    patient_id = random.choice(patients)
    allergen = fake.word().replace("'", "''")
    severity = random.choice(['mild','moderate','severe'])
    notes = fake.text(max_nb_chars=50).replace("'", "''")
    print(f"INSERT INTO Allergies (patient_id, allergen, severity, notes) VALUES ({patient_id}, '{allergen}', '{severity}', '{notes}');")

# --- Feedback ---
for i in range(NUM_FEEDBACK):
    patient_id = random.choice(patients)
    doctor_id = random.choice(doctors)
    comments = fake.sentence().replace("'", "''")
    print(f"INSERT INTO Feedback (patient_id, doctor_id, rating, comments, date) VALUES ({patient_id}, {doctor_id}, {random.randint(1,5)}, '{comments}', '{fake.date_this_year()}');")

# --- AuditLogs ---
for i in range(NUM_AUDITLOGS):
    user_id = random.randint(100,200)
    action = fake.sentence().replace("'", "''")
    print(f"INSERT INTO AuditLogs (user_id, action) VALUES ({user_id}, '{action}');")