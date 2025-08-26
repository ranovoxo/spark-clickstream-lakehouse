import argparse
from pyspark.sql import functions as F
from common import spark, click_schema

def main(data_dir: str, lake_dir: str):
    sp = spark("bronze-batch")
    schema = click_schema()


    # reading in raw json files
    raw = (
        sp.read.schema(schema).json(f"{data_dir}/raw_logs/*.json")
    )

    # adding ingest_date column for partitioning and data-quality flags

    bronze = (
        raw
        .withColumn("ingest_date", F.to_date("ts"))
        .withColumn(
            "is_bad",
            F.col("ts").isNull() |
            F.col("url").isNull() |
            (F.col("status") < F.lit(100)) | (F.col("status") > F.lit(599))
        )
    )

    # filter out bad records into separate parquet file
    (
        bronze.filter("is_bad")
        .write.mode("overwrite")
        .parquet(f"{lake_dir}/bronze_quarantine")
    )

    # only retain good records and write into bronze parquet
    (
        bronze.filter("NOT is_bad")
        .write.mode("overwrite")
        .partitionBy("ingest_date")
        .parquet(f"{lake_dir}/bronze")
    )
    bronze.show(20)

    sp.stop()

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="Path to ./data")
    ap.add_argument("--lake", required=True, help="Path to ./lake")
    args = ap.parse_args()
    main(args.data, args.lake)