#Example 2: Apache Spark (Batch Example)

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("EasyExample").getOrCreate()
df = spark.createDataFrame([("Alice", 25), ("Bob", 30)], ["Name", "Age"])
df.show()
