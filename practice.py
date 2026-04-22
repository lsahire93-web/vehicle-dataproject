from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("Practice").getOrCreate()
sc= spark.sparkContext
data = [("Alice", 34), ("Bob", 45), ("Charlie", 29)]
rdd1 = sc.parallelize(data)
print(rdd1.collect())


rdd_from_file = sc.textFile("C:/Users/Hemant/OneDrive/Desktop/you")
print(rdd_from_file.collect())
 
rdd2 = sc.parallelize([1, 2, 3, 4, 5])
squared_rdd = rdd2.map(lambda x: x**2)
print(squared_rdd.collect())   

filtered_rdd = rdd2.filter(lambda x: x % 2 == 0)
print(filtered_rdd.collect())