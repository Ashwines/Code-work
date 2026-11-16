# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC #Learn about DBUtils
# MAGIC 1. Learn about dbutils functions (first cut)
# MAGIC 2. Learn about widgets
# MAGIC 3. Learn about child notebook calls passing parameters
# MAGIC
# MAGIC Under dbutils we are learning:<br>
# MAGIC - Some of important dbutils we have to know..
# MAGIC - dbutils.fs with extended options as an alternative for %fs magic command (we learn to a better extend here, later also we apply this..)
# MAGIC - dbutils.notebook with extended options (pass params, running of child nb in background, response status of the child notebook etc., ) as an alternative for %run magic command (we learn to some extend here, but more in detail when applying in project)
# MAGIC - dbutils.widgets (we learn to a better extend here)
# MAGIC - dbutils.secrets/credentials (learn this later)

# COMMAND ----------

# MAGIC %md
# MAGIC #####1. Display the list databricks utils

# COMMAND ----------

dbutils.help()
#all preview & experimental functions, we are not bothering much..
#Below dbutils is the comprehensive one, out of which we are going to concentrate currently on notebook, widgets and fs for now

# COMMAND ----------

# MAGIC %md
# MAGIC #####2. Notebook utils help

# COMMAND ----------

#Seeking help on a particular category(attribute) like fs/notebook etc.,
dbutils.fs.help()
#Seeking help on a particular function like fs.cp or fs.mv etc.,
dbutils.fs.help("ls")

# COMMAND ----------

# MAGIC %md
# MAGIC ###3. FS Commands

# COMMAND ----------

dbutils.fs.help()

# COMMAND ----------

print("lets learn all fs commands options...")
print("copying")
status=dbutils.fs.cp("/Volumes/workspace/default/volumewd38_datalake/dbfs_cloudfs_data","/Volumes/workspace/default/volumewd38_datalake/somedir/",True)
print(f"file copy is {status}")
dbutils.fs.cp("dbfs:///Volumes/workspace/default/volumewd38_datalake/dbfs_cloudfs_data/accounts.csv","dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/accounts_archive.csv")

# COMMAND ----------

# MAGIC %fs ls /Volumes/workspace/default/volumewd38_datalake/somedir/

# COMMAND ----------

print("head of 13 rows (200 bytes of content)")
#print(dbutils.fs.head("dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/accounts_archive.csv",200))

print("listing")
list_of_directory_content=dbutils.fs.ls("/Volumes/workspace/default/volumewd38_datalake/somedir/")
for i in list_of_directory_content:
    print(i.path)

print("make directory")
dbutils.fs.mkdirs("/Volumes/workspace/default/volumewd38_datalake/somedir/somedir2")
dbutils.fs.cp("/Volumes/workspace/default/volumewd38_datalake/dbfs_cloudfs_data","/Volumes/workspace/default/volumewd38_datalake/somedir/somedir2/",True)
print("remove files & directories")
dbutils.fs.rm("/Volumes/workspace/default/volumewd38_datalake/somedir/somedir2/accounts_archive.csv")
dbutils.fs.rm("dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/somedir2",recurse=True)

print("move for moving or renaming")
dbutils.fs.mkdirs("/Volumes/workspace/default/volumewd38_datalake/somedir/somedir2/")
#Move file activity
#dbutils.fs.mv("dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/accounts_archive.csv","dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/somedir2/")
#Rename file activity
#dbutils.fs.mv("dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/accounts_backup.csv","dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/accounts_bkp.csv")
#mv directory activity
dbutils.fs.mkdirs("/Volumes/workspace/default/volumewd38_datalake/somedir/somedir3/")
#dbutils.fs.mv("dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/somedir2","dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/somedir3",recurse=True)

print("put to write some data into a file")
somedata="some data i am getting from local fs or some other source, this data i want to store in DBFS FS?"
dbutils.fs.put("dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/manual_data.txt",somedata,True)
print("read from file")
print(dbutils.fs.head("dbfs:///Volumes/workspace/default/volumewd38_datalake/somedir/manual_data.txt"))

# COMMAND ----------

# MAGIC %md
# MAGIC ####When do we use magic command (just for direct execution with limited options) or dbutils (execution and usage of the output for some other operations)?

# COMMAND ----------

# MAGIC %fs ls /Volumes/workspace/default/volumewd38_datalake/somedir

# COMMAND ----------

list_of_files_dirs=dbutils.fs.ls("/Volumes/workspace/default/volumewd38_datalake/somedir")
for i in list_of_files_dirs:
    if i.isDir():
        print(i.path,"is a directory")
    else:
        print(i.path, 'is a file')


# COMMAND ----------

print(dbutils.fs.head("/Volumes/workspace/default/volumewd36/sample_healthcare_patients1.csv"))
dbutils.fs.put("dbfs:///Volumes/workspace/default/volumewd36/sample_healthcare_patients1.csv","put something",True)
print("see the data in the file")
print(dbutils.fs.head("/Volumes/workspace/default/volumewd36/sample_healthcare_patients1.csv"))
dbutils.fs.rm("/Volumes/workspace/default/volumewd36/healthcare/sample_healthcare_patients1.csv")

# COMMAND ----------

# MAGIC %md
# MAGIC #####4. Widgets utils help

# COMMAND ----------

dbutils.widgets.help()

# COMMAND ----------

# MAGIC %md
# MAGIC ###Widgets utility used for adding the features/components/widgets into our notebook for performing dynamic/parameterized approaches

# COMMAND ----------

print("can you create a textbox widget")
dbutils.widgets.text("tablename","cities","enter the tablename to query")

# COMMAND ----------

print("can you get the value of the widget using dbutils.widgets.get and store into a local python variable tblname")
tblname=dbutils.widgets.get("tablename")
print("user passed the value of ?",tblname)

# COMMAND ----------

#Implemented "DYNAMIC SQL" usecase in Databricks
display(spark.sql(f"select * from default.{tblname} limit 10"))

# COMMAND ----------

dbutils.widgets.removeAll()

# COMMAND ----------

dbutils.widgets.help()

# COMMAND ----------

dbutils.widgets.dropdown("dropdown_widget","Senthil",["Senthil","Balaji","Arun"],"Select your name")
aspirant_name_chosen=dbutils.widgets.get("dropdown_widget")
print("Good morning",aspirant_name_chosen)

# COMMAND ----------

dbutils.widgets.multiselect("multiselect_widget","wd36",["wd32","we43","we45","wd36",'wd38','we49'],"Select your team name")
all_batches=dbutils.widgets.get("multiselect_widget")
print(all_batches)
all_batches_lst=all_batches.split(",")
for i in all_batches_lst:
    print(f"hello team {i}")
#print("You have chosen the team name as",all_batches)

# COMMAND ----------

#Interview question- how to access some value from the given string
fullname="mohamed kader irfan"
fname=fullname.split(" ")[0]
lname=fullname.split(" ")[-1]
print(fname, 'and', lname)

# COMMAND ----------

dbutils.widgets.combobox("combobox_widget","wd36",["wd32","we43","we45","wd36"],"Select your team name")
combobox_value=dbutils.widgets.get("combobox_widget")
print("Good morning",combobox_value)

# COMMAND ----------

dbutils.widgets.text("team_name","WD36","This is to represent our team name")

# COMMAND ----------

text_box_value1=dbutils.widgets.get("team_name")
print("Good Morning ",text_box_value1)

# COMMAND ----------

dbutils.widgets.dropdown("listbox","wd36",["wd32","we43","we45","wd36"],"Team names drop down")
listbox_value2=dbutils.widgets.get("listbox")
print("Good morning",listbox_value2)

# COMMAND ----------

dbutils.widgets.combobox("combobox","we47",["wd32","we43","we45","we47"],"Team names combo box")

# COMMAND ----------

dbutils.widgets.multiselect("multiselect","wd36",["wd32","we43","we45","wd36"],"Team names multiselect")

# COMMAND ----------

dict_all_widgets=dbutils.widgets.getAll()
print(dict_all_widgets)

# COMMAND ----------

# MAGIC %md
# MAGIC #####4. Calling a child notebook (example_child_notebook.ipynb) from this parent notebook with parameters
# MAGIC dbutils.widgets.text("param1", "default_value", "Your input parameter")<br>
# MAGIC param_value = dbutils.widgets.get("param1")<br>
# MAGIC print("printing the parameters",param_value)

# COMMAND ----------

child_return_value=dbutils.notebook.run("/Workspace/Users/infoblisstech@gmail.com/databricks-code-repo/databricks_workouts_2025/1_DATABRICKS_NOTEBOOK_FUNDAMENTALS/4_child_notebook", 180,{"table_name":"cities1"})

# COMMAND ----------

if True:
    dbutils.notebook.run("/Workspace/Users/infoblisstech@gmail.com/databricks-code-repo/databricks_workouts_2025/1_DATABRICKS_NOTEBOOK_FUNDAMENTALS/4_child_notebook",600)
else:
    dbutils.notebook.run("/Workspace/Users/infoblisstech@gmail.com/databricks-code-repo/databricks_workouts_2025/1_DATABRICKS_NOTEBOOK_FUNDAMENTALS/4_child_notebook",300)

# COMMAND ----------

import time
for i in range(13):
    dbutils.notebook.run("/Workspace/Users/infoblisstech@gmail.com/databricks-code-repo/databricks_workouts_2025/1_DATABRICKS_NOTEBOOK_FUNDAMENTALS/4_child_notebook",300)
    time.sleep(10)

# COMMAND ----------

dbutils.widgets.removeAll()