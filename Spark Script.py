import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# --- 1. SETUP ---
args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# --- 2. READ DATA ---
datasource0 = glueContext.create_dynamic_frame.from_catalog(
    database = "pollution_db", 
    table_name = "team_07_pollution_data_lake", 
    transformation_ctx = "datasource0"
)

# Converting to DataFrame so we can rename easily
df = datasource0.toDF()

# --- 3. THE FIX: MANUALLY RENAME COLUMNS ---
# We select the specific 'col' numbers and give them real names
# This ignores whatever the Crawler thinks the names are.
df_mapped = df.select(
    df["col1"].alias("date"),
    df["col3"].alias("state"),
    df["col4"].alias("county"),
    df["col5"].alias("city"),
    df["col6"].alias("o3_mean"),
    df["col9"].alias("o3_aqi"),
    df["col10"].alias("co_mean"),
    df["col13"].alias("co_aqi"),
    df["col14"].alias("so2_mean"),
    df["col17"].alias("so2_aqi"),
    df["col18"].alias("no2_mean"),
    df["col21"].alias("no2_aqi")
)

# --- 4. REMOVE THE HEADER ROW ---
# Since the crawler thought the header was data, the first row 
# actually says "Date", "State", etc. We remove it.
df_clean = df_mapped.filter(df_mapped["date"] != "Date")

# --- 5. WRITE CLEAN DATA ---
output_path = "s3://team-07-pollution-data-lake/processed_data/" 

df_clean.write.mode("overwrite").format("csv").option("header", "true").save(output_path)

job.commit()