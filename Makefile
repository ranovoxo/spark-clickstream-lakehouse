# Variables
SPARK = docker exec spark_app spark-submit

DATA_DIR = ./data
LAKE_DIR = ./lake

.PHONY: bronze stream gold demo clean

# Run bronze batch job
bronze:
	$(SPARK) jobs/bronze_batch.py --data $(DATA_DIR) --lake $(LAKE_DIR)

# Run streaming sessionization (trigger once for demo)
stream:
	$(SPARK) jobs/stream_sessionize_once.py --data $(DATA_DIR) --lake $(LAKE_DIR)

# Run daily aggregates
gold:
	$(SPARK) jobs/daily_aggregates.py --lake $(LAKE_DIR) --users $(DATA_DIR)/users.csv --out $(LAKE_DIR)/gold_daily

# Run full pipeline: bronze -> stream -> gold
demo: bronze stream gold

# Remove Spark outputs
clean-lake:
	rm -rf lake/*

# Remove checkpoints only
clean-checkpoints:
	find lake -type d -name "_chk" -exec rm -rf {} +

# Reset raw data (remove all except sample.json and users.csv)
clean-data:
	find data/raw_logs -type f ! -name "sample.json" -delete
	find data/stream_in -type f ! -name "sample.json" -delete

# Run all cleanup
clean-all: clean-lake clean-checkpoints clean-data

