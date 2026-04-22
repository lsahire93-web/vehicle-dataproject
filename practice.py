from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("Practice").getOrCreate()
sc= spark.sparkContext
data = [("Alice", 34), ("Bob", 45), ("Charlie", 29)]
rdd1 = sc.parallelize(data)
print(rdd1.collect())


rdd_from_file = sc.textFile("C:/Users/Hemant/OneDrive/Desktop/you")
print(rdd_from_file.collect())
