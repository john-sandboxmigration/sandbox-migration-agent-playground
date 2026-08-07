from pyspark.sql import SparkSession
from pyspark.sql import functions as functions


spark = SparkSession.builder.getOrCreate()
summary = spark.range(100).select(functions.sum("id").alias("total"))
summary.show()
