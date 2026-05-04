from pyspark import pipelines as dp

@dp.table
def users():
    return (spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "parquet")
        .option("cloudFiles.inferColumnTypes", "true")
        .load("/Volumes/dev/default/landing"))