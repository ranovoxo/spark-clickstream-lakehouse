from pyspark.sql import SparkSession, types as T

def spark(app_name: str = "spark-clickstream"):
    return (
        SparkSession.builder
        .appName(app_name)
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.sql.files.maxPartitionBytes", 134217728) # 128MB
        .getOrCreate()
    )

def click_schema():
    return T.StructType([
        T.StructField("ts", T.TimestampType(), True),
        T.StructField("user_id", T.StringType(), True),
        T.StructField("ip", T.StringType(), True),
        T.StructField("url", T.StringType(), True),
        T.StructField("referrer", T.StringType(), True),
        T.StructField("ua", T.StringType(), True),
        T.StructField("latency_ms", T.IntegerType(), True),
        T.StructField("status", T.IntegerType(), True)

    ])

