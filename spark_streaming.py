# from pyspark.sql import SparkSession
# from pyspark.sql.types import *
# from pyspark.sql.functions import col
# from mongo_utils import save_to_mongo

# spark = SparkSession.builder \
#     .appName("Live Patient Monitoring") \
#     .getOrCreate()

# schema = StructType([
#     StructField("patient_id", StringType(), True),
#     StructField("heart_rate", IntegerType(), True),
#     StructField("temperature", DoubleType(), True),
#     StructField("spo2", IntegerType(), True),
#     StructField("timestamp", StringType(), True)
# ])

# df = spark.readStream \
#     .schema(schema) \
#     .json("patient_stream")

# def write_to_mongo(batch_df, batch_id):
#     batch_df.foreach(save_to_mongo)

# query = df.writeStream \
#     .foreachBatch(write_to_mongo) \
#     .option("checkpointLocation", "checkpoint") \
#     .start()

# query.awaitTermination()

from pyspark.sql import SparkSession
from pyspark.sql.types import *
from mongo_utils import save_to_mongo

# ================= SPARK SESSION =================
spark = SparkSession.builder \
    .appName("Live ICU Patient Monitoring") \
    .getOrCreate()

# ================= SCHEMA =================
schema = StructType([
    StructField("room_id", StringType(), True),      # ⬅️ WAJIB
    StructField("patient_id", StringType(), True),
    StructField("heart_rate", IntegerType(), True),
    StructField("temperature", DoubleType(), True),
    StructField("spo2", IntegerType(), True),
    StructField("timestamp", StringType(), True)
])

# ================= STREAM SOURCE =================
df = spark.readStream \
    .schema(schema) \
    .json("patient_stream")

# ================= WRITE TO MONGO =================
def write_to_mongo(batch_df, batch_id):
    batch_df.foreach(save_to_mongo)

query = df.writeStream \
    .foreachBatch(write_to_mongo) \
    .option("checkpointLocation", "checkpoint") \
    .start()

query.awaitTermination()