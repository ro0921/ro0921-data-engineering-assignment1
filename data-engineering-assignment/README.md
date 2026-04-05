# Employee Data Pipeline (PySpark + PostgreSQL + Docker)

## 1. Project Overview

This project demonstrates an end-to-end **data engineering pipeline** that processes employee data using **PySpark**, performs data cleaning and transformation, and loads the processed data into a **PostgreSQL** database.

All components are containerized with **Docker Compose** so the environment is consistent and reproducible.

---

## 2. Tech Stack

* **Python** – data scripting and processing
* **PySpark** – distributed ETL execution
* **PostgreSQL** – relational data storage
* **Docker & Docker Compose** – container orchestration and isolation

---

## 3. Project Structure

```
DATA-ENGINEERING-ASSIGNMENT/
│
├── data/                      # Input and output CSV files
│   ├── employees_raw.csv      # Raw source data
│   ├── cleaned_data/          # Cleaned output data from Spark
│
├── scripts/                   # PySpark and helper scripts
│   ├── generate_data.py       # Data generation script
│   ├── spark_job.py           # PySpark ETL pipeline
│
├── spark/                     # Spark support files
│   ├── postgresql-42.7.10.jar # PostgreSQL JDBC driver for Spark
│
├── sql/                       # SQL schema and database scripts
│   ├── create_tables.sql      # Database schema definitions
│
├── docker-compose.yml         # Docker Compose configuration
├── README.md                  # Project documentation
```

---

## 4. Setup and Execution Steps

### 4.1 Start Docker containers

```powershell
docker-compose up -d
```

Starts PostgreSQL and Spark containers in detached mode so they run in the background.

### 4.2 Verify running containers

```powershell
docker ps
```

Checks that the `postgres_db` and `spark` containers are up and running.

### 4.3 Run the PySpark job

```powershell
docker compose exec -T spark spark-submit --master local[*] --jars /app/jars/postgresql-42.7.10.jar /app/scripts/spark_job.py
```

Executes the Spark application inside the Spark container, using all available local cores and loading the PostgreSQL JDBC driver from `/app/jars`.

### 4.4 Access PostgreSQL

```powershell
docker exec -it postgres_db psql -U admin -d employee_db
```

Opens a PostgreSQL shell connected to the `employee_db` database for verification.

### 4.5 SQL verification commands

```sql
\dt
SELECT COUNT(*) FROM employees_clean;
SELECT * FROM employees_clean LIMIT 5;
```

Verifies the `employees_clean` table exists and checks the row count and sample records.

---

## 5. Pipeline Flow

Data Generation → Data Cleaning → Transformation → Load to PostgreSQL

This pipeline reads raw CSV data, cleans and enriches it with Spark, then writes the final results into the PostgreSQL database.

---

## 6. How the Pipeline Works

1. **Data Generation**
   * `employees_raw.csv` contains raw employee data.
2. **Data Cleaning**
   * Spark removes duplicates, fills nulls, and validates email/hire date fields.
3. **Transformation**
   * Spark standardizes names, normalizes emails, computes age and tenure, and categorizes salary.
4. **Load to PostgreSQL**
   * Spark writes the cleaned and transformed dataset to the `employees_clean` table using JDBC.

---

## 7. Data Cleaning & Transformation

The Spark job performs:

* Duplicate removal based on `employee_id`
* Null handling for critical columns
* Email validation using regex
* Date conversion and future-date filtering
* Salary cleanup and numeric casting
* Name standardization and email normalization
* Age, tenure, and salary band enrichment
* Output to `/app/data/cleaned_data` and PostgreSQL

---

## 8. PostgreSQL Integration

The Spark application uses the PostgreSQL JDBC driver located at:

* `/app/jars/postgresql-42.7.10.jar`

This allows Spark to write directly to PostgreSQL using JDBC at:

* `jdbc:postgresql://postgres:5432/employee_db`

---

## 9. Useful Notes for Windows PowerShell

* Run commands from the repository root: `C:\Users\Acer\OneDrive\Desktop\data-engineering-assignment`
* Use `docker-compose up -d` to start the services.
* Use the exact Spark execution command with `docker compose exec -T spark ...` so the JDBC jar is applied correctly.

---

## 10. Verification

After running the Spark job, confirm the pipeline by checking:

* `data/cleaned_data/` contains cleaned CSV output
* PostgreSQL table `employees_clean` has rows loaded from Spark

Then run the SQL verification commands inside PostgreSQL.

---

## 11. Troubleshooting

* If Spark cannot find data, verify `/app/data` is mounted correctly.
* If JDBC fails, ensure `/app/jars/postgresql-42.7.10.jar` exists and is mounted.
* If PostgreSQL connection issues appear, verify credentials:
  * User: `admin`
  * Password: `admin`
  * Database: `employee_db`

---

## 12. Key Highlights

* End-to-end ETL pipeline using Docker and PySpark
* PostgreSQL integration via JDBC
* Beginner-friendly Docker Compose workflow
* Clear separation between raw data, scripts, and database schema

---

## 13. Author

Rohan Amal
(Data Engineering Enthusiast)

---
