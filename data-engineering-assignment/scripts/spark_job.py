import logging
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

# ============================================
# LOGGING CONFIGURATION
# ============================================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============================================
# MAIN FUNCTION
# ============================================
def main():
    try:
        # ============================================
        # SPARK SESSION INITIALIZATION
        # ============================================
        spark = SparkSession.builder \
            .master("local[*]") \
            .appName("Employee Data Pipeline") \
            .config("spark.jars", "/app/jars/postgresql-42.7.10.jar") \
            .getOrCreate()

        logger.info("Spark Session Started")

        # ============================================
        # FILE PATHS
        # ============================================
        INPUT_PATH = "/app/data/employees_raw.csv"
        OUTPUT_PATH = "/app/data/cleaned_data"

        # ============================================
        # POSTGRES CONFIGURATION
        # ============================================
        POSTGRES_URL = "jdbc:postgresql://postgres:5432/employee_db"

        POSTGRES_PROPERTIES = {
            "user": "admin",
            "password": "admin",
            "driver": "org.postgresql.Driver"
        }

        TABLE_NAME = "employees_clean"

        # ============================================
        # READ RAW DATA
        # ============================================
        df = spark.read.csv(INPUT_PATH, header=True, inferSchema=True)
        logger.info("Raw Data Loaded Successfully")

        # ============================================
        # DATA CLEANING
        # ============================================

        # Remove duplicate records
        df = df.dropDuplicates(["employee_id"])

        # Remove rows with critical null values
        df = df.dropna(subset=["employee_id", "first_name", "last_name", "email"])

        # Validate email format
        df = df.filter(col("email").rlike("^[A-Za-z0-9+_.-]+@[A-Za-z0-9.-]+$"))

        # Convert string to date
        df = df.withColumn("hire_date", to_date("hire_date"))
        df = df.withColumn("birth_date", to_date("birth_date"))

        # Remove invalid future hire dates
        df = df.filter(col("hire_date").isNotNull())
        df = df.filter(col("hire_date") <= current_date())

        # ============================================
        # DATA TRANSFORMATIONS
        # ============================================

        # Standardize names
        df = df.withColumn("first_name", initcap(col("first_name")))
        df = df.withColumn("last_name", initcap(col("last_name")))

        # Normalize email
        df = df.withColumn("email", lower(col("email")))

        # Clean salary (remove symbols safely)
        df = df.withColumn("salary", regexp_replace(col("salary"), "[$,]", ""))
        df = df.withColumn("salary", col("salary").cast("double"))

        # Handle null salary
        df = df.fillna({"salary": 0})

        # Age calculation
        df = df.withColumn(
            "age",
            floor(datediff(current_date(), col("birth_date")) / 365)
        )

        # Tenure calculation
        df = df.withColumn(
            "tenure_years",
            round(datediff(current_date(), col("hire_date")) / 365, 1)
        )

        # Salary categorization
        df = df.withColumn(
            "salary_band",
            when(col("salary") < 50000, "Junior")
            .when((col("salary") >= 50000) & (col("salary") <= 80000), "Mid")
            .otherwise("Senior")
        )

        # ============================================
        # DATA ENRICHMENT
        # ============================================

        # Full name column
        df = df.withColumn("full_name", concat_ws(" ", col("first_name"), col("last_name")))

        # Extract email domain
        df = df.withColumn("email_domain", split(col("email"), "@").getItem(1))

        # Standardize status column
        df = df.withColumn(
            "status",
            when(lower(col("status")) == "active", "Active")
            .when(lower(col("status")) == "inactive", "Inactive")
            .otherwise("Active")
        )

        # ============================================
        # FINAL DATAFRAME (SCHEMA ALIGNMENT)
        # ============================================
        df_final = df.select(
            col("employee_id").cast(IntegerType()),
            "first_name",
            "last_name",
            "full_name",
            "email",
            "email_domain",
            "hire_date",
            "job_title",
            "department",
            col("salary").cast(DecimalType(10, 2)),
            "salary_band",
            col("manager_id").cast(IntegerType()),
            "address",
            "city",
            "state",
            "zip_code",
            "birth_date",
            col("age").cast(IntegerType()),
            col("tenure_years").cast(DecimalType(3, 1)),
            "status"
        )

        # ============================================
        # WRITE CLEANED DATA TO CSV
        # ============================================
        df_final.write.mode("overwrite").option("header", True).csv(OUTPUT_PATH)
        logger.info("Cleaned Data Written to CSV")

        # ============================================
        # LOAD DATA INTO POSTGRESQL
        # ============================================
        df_final.write.jdbc(
            url=POSTGRES_URL,
            table=TABLE_NAME,
            mode="overwrite",
            properties=POSTGRES_PROPERTIES
        )

        logger.info("Data Successfully Loaded into PostgreSQL")

        # ============================================
        # STOP SPARK SESSION
        # ============================================
        spark.stop()
        logger.info("Pipeline Completed Successfully")

    except Exception as e:
        logger.error(f"Pipeline Failed: {e}", exc_info=True)


# ============================================
# ENTRY POINT
# ============================================
if __name__ == "__main__":
    main()