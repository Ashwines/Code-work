# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC ![](https://fplogoimages.withfloats.com/actual/68009c3a43430aff8a30419d.png)

# COMMAND ----------

# MAGIC %md
# MAGIC # Healthcare Data Utilities Usecase2
# MAGIC
# MAGIC ## Objective
# MAGIC This notebook demonstrates how to design Databricks notebook using Markdown
# MAGIC and how to work with Databricks utilities such as dbutils.fs, dbutils.widgets,
# MAGIC and dbutils.notebook using Volumes.
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ## Project Workflow
# MAGIC 1. Create folder structure using Volumes
# MAGIC 2. Create sample healthcare data
# MAGIC 3. Perform file operations using dbutils.fs
# MAGIC 4. Parameterize execution using widgets
# MAGIC 5. Exit notebook with execution status

# COMMAND ----------

# MAGIC %md
# MAGIC ## Folder Structure
# MAGIC
# MAGIC | Folder | Purpose |
# MAGIC |------|---------|
# MAGIC | raw | Incoming healthcare files |
# MAGIC | processed | Validated healthcare data |
# MAGIC | archive | Historical data |
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ## Learning Outcome
# MAGIC Our Aspirants will understand notebook design, parameterization, and fs, notebook, widgets using Databricks utilities.

# COMMAND ----------

# MAGIC %md
# MAGIC 1. Define Base Paths using python variable <br>
# MAGIC base_path = "/Volumes/workspace/default/volumewd36" <br>
# MAGIC Create raw_path, processed_path and archive_path as given below... <br>
# MAGIC raw_path = f"{base_path}/raw" <br>
# MAGIC processed_path = f"{base_path}/processed" <br>
# MAGIC archive_path = f"{base_path}/archive"

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE VOLUME IF NOT EXISTS workspace.default.usage_metrics;
# MAGIC      

# COMMAND ----------


BASE_PATH = "/Volumes/workspace/default/usage_metrics/healthcare"

folders = [
    "landing",
    "processing",
    "archive",
    "error",
    "output"
]

for folder in folders:
    dbutils.fs.mkdirs(f"{BASE_PATH}/{folder}")

print("Healthcare folder structure created successfully!")

# COMMAND ----------

# MAGIC %md
# MAGIC 2. dbutils Usecase – Create Directories using the above path variables..

# COMMAND ----------

import requests

url = "https://public.tableau.com/app/sample-data/mobile_os_usage.csv"

response = requests.get(url, timeout=30)
response.raise_for_status()

csv_data = response.text

destination = "/Volumes/workspace/default/usage_metrics/mobile_os_usage.csv"

result = dbutils.fs.put(destination, csv_data, overwrite=True)

print("File written successfully:", result)

# COMMAND ----------

# MAGIC %md
# MAGIC 3. dbutils Usecase – Create Sample Healthcare File <br>
# MAGIC sample_data = """patient_id,patient_name,age,gender
# MAGIC 1,John Doe,68,M
# MAGIC 2,Jane Smith,54,F
# MAGIC """
# MAGIC
# MAGIC TODO: Write this file content into raw folder created earlier... using dbutils.fs.......

# COMMAND ----------

file_path = "/Volumes/workspace/default/usage_metrics/mobile_os_usage.csv"

df1 = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .csv(file_path)
)


df1 = (
    df1
    .withColumnRenamed(
        "Mobile Operating System",
        "mobile_operating_system"
    )
    .withColumnRenamed(
        "Percent of Usage",
        "percent_of_usage"
    )
)

df1.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.mobile_os_usage")

print("Table created successfully")

# COMMAND ----------

# MAGIC %md
# MAGIC 4. dbutils Usecase - list the file created <br>
# MAGIC TODO: List all files available in raw folder using the dbutils command <br>
# MAGIC dbutils.fs......

# COMMAND ----------

dbutils.fs

# COMMAND ----------

# MAGIC %md
# MAGIC 5. dbutils Usecase – Copy File (raw → processed)

# COMMAND ----------


BASE_PATH = "/Volumes/workspace/default/usage_metrics/healthcare"

folders = [
    "landing",
    "processing",
    "archive",
    "error",
    "output"
]

for folder in folders:
    dbutils.fs.mkdirs(f"{BASE_PATH}/{folder}")

print("Healthcare folder structure created successfully!")


# Define Base Path
base_path = "/Volumes/workspace/default/volumewd36"

# Define folder paths
raw_path = f"{base_path}/raw"
processed_path = f"{base_path}/processed"
archive_path = f"{base_path}/archive"

# Display paths
print("Base Path:", base_path)
print("Raw Path:", raw_path)
print("Processed Path:", processed_path)
print("Archive Path:", archive_path)

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE VOLUME IF NOT EXISTS workspace.default.volumewd36;
# MAGIC

# COMMAND ----------


base_path = "/Volumes/workspace/default/volumewd36"

raw_path = f"{base_path}/raw"
processed_path = f"{base_path}/processed"
archive_path = f"{base_path}/archive"

dbutils.fs.mkdirs(raw_path)
dbutils.fs.mkdirs(processed_path)
dbutils.fs.mkdirs(archive_path)

print("All directories created successfully!")

# Sample healthcare data
sample_data = """patient_id,patient_name,age,gender
1,John Doe,68,M
2,Jane Smith,54,F
"""

# Define file path
file_path = f"{raw_path}/patient_data.csv"

# Write data into the raw folder
dbutils.fs.put(file_path, sample_data, True)

print("Healthcare sample file created successfully!")

dbutils.fs.cp(
    f"{raw_path}/patient_data.csv",
    f"{processed_path}/patient_data.csv"
)

print("File copied successfully from raw to processed!")

# COMMAND ----------

# MAGIC %md
# MAGIC 6. dbutils widget usecase - Create dropdown and text widgets... <br>
# MAGIC TODO: Create a dropdown widget for environment (dev, qa, prod) using <br>
# MAGIC TODO: Create a text widget for owner name
# MAGIC
# MAGIC

# COMMAND ----------

# Create dropdown widget for environment
dbutils.widgets.dropdown(
    "environment",
    "dev",
    ["dev", "qa", "prod"],
    "Select Environment"
)

# Create text widget for owner name
dbutils.widgets.text(
    "owner_name",
    "Ashwin",
    "Enter Owner Name"
)

print("Widgets created successfully!")

environment = dbutils.widgets.get("environment")
owner_name = dbutils.widgets.get("owner_name")

print("Environment:", environment)
print("Owner Name:", owner_name)

# COMMAND ----------

# MAGIC %md
# MAGIC 7. dbutils widget Usecase – Read Widget Values environment and owner and print in the screen

# COMMAND ----------


# Read widget values
environment = dbutils.widgets.get("environment")
owner_name = dbutils.widgets.get("owner_name")

# Print widget values
print("Selected Environment:", environment)
print("Owner Name:", owner_name)

# COMMAND ----------

# MAGIC %md
# MAGIC 8. dbutils widget Usecase – Move the above processed File to Archive

# COMMAND ----------


# Define source and destination paths
source_file = f"{processed_path}/patient_data.csv"
destination_file = f"{archive_path}/patient_data.csv"

# Move file from processed to archive
dbutils.fs.mv(source_file, destination_file)

print("File moved successfully from processed to archive!")

print("Processed folder:")
display(dbutils.fs.ls(processed_path))

print("Archive folder:")
display(dbutils.fs.ls(archive_path))

# COMMAND ----------

# MAGIC %md
# MAGIC 9. dbutils notebook usecase - Run the notebook4 using the dbutils command
# MAGIC /Workspace/Users/infoblisstech@gmail.com/databricks-code-repo/databricks_workouts_2025/1_USECASES_NB_FUNDAMENTALS/4_child_nb_dataload

# COMMAND ----------


# Define child notebook path
child_notebook = "/Workspace/Users/ashwinesit95@gmail.com/Code-work/databricks_script/1_USECASES_NB_FUNDAMENTALS/4_child_nb_dataload"

# Execute child notebook
result = dbutils.notebook.run(child_notebook, 300)

print("Child Notebook Result:", result)

# COMMAND ----------

# MAGIC %md
# MAGIC 10. dbutils notebook usecase - exit this notebook 
# MAGIC TODO: Exit notebook with a success message
# MAGIC dbutils.notebook._____("Pipeline completed successfully")
# MAGIC

# COMMAND ----------


dbutils.notebook.exit("Pipeline completed successfully")