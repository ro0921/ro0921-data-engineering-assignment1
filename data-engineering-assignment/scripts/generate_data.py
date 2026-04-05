import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

data = []

for i in range(1000):
    employee_id = random.randint(1000, 9999)

    first_name = fake.first_name()
    last_name = fake.last_name()

    # Messy email formats
    email_options = [
        f"{first_name}.{last_name}@company.com",
        f"{first_name}{last_name}@COMPANY.COM",
        f"{first_name}@company",
        None
    ]
    email = random.choice(email_options)

    # Some future dates (wrong data)
    hire_date = fake.date_between(start_date='-5y', end_date='+2y')

    job_title = fake.job()
    department = random.choice(['IT', 'HR', 'Sales', 'analytics', 'FINANCE'])

    # Salary with symbols
    salary = random.choice([
        f"${random.randint(30000,100000):,}",
        random.randint(30000,100000),
        None
    ])

    manager_id = random.choice([random.randint(1000, 2000), None])

    address = fake.address()
    city = fake.city()
    state = fake.state_abbr()
    zip_code = fake.zipcode()

    birth_date = fake.date_of_birth(minimum_age=22, maximum_age=60)

    status = random.choice(['Active', 'inactive', None])

    data.append([
        employee_id, first_name, last_name, email, hire_date,
        job_title, department, salary, manager_id,
        address, city, state, zip_code, birth_date, status
    ])

columns = [
    "employee_id","first_name","last_name","email","hire_date",
    "job_title","department","salary","manager_id",
    "address","city","state","zip_code","birth_date","status"
]

df = pd.DataFrame(data, columns=columns)

# Save file
df.to_csv("../data/employees_raw.csv", index=False)

print("CSV file generated successfully!")