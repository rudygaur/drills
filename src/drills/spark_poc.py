from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# 1. Start a local Spark session using all CPU cores
spark = SparkSession.builder.appName("smoke-test").master("local[*]").getOrCreate()
print(f"Spark version: {spark.version}")

# 2. Create a small DataFrame
data = [
    ("A001", "Rudransh", "Mumbai", 150000.0),
    ("A002", "Priya", "Pune", 82000.0),
    ("A003", "Arjun", "Mumbai", 230000.0),
    ("A004", "Meera", "Bengaluru", 50000.0),
    ("A005", "Karan", "Pune", 120000.0),
]
df = spark.createDataFrame(data, ["account_id", "name", "city", "balance"])
df.show()

# 3. Transformation: add a column
df = df.withColumn(
    "tier",
    F.when(F.col("balance") >= 100000, "premium").otherwise("standard"),
)

# 4. Aggregation with the DataFrame API
summary = (
    df.groupBy("city")
    .agg(
        F.count("*").alias("accounts"),
        F.round(F.avg("balance"), 2).alias("avg_balance"),
    )
    .orderBy(F.desc("avg_balance"))
)
summary.show()

# 5. Same idea with Spark SQL
df.createOrReplaceTempView("accounts")
spark.sql("""
    SELECT tier, COUNT(*) AS n, SUM(balance) AS total
    FROM accounts
    GROUP BY tier
""").show()

# 6. Write to Parquet and read it back
df.write.mode("overwrite").parquet("output/accounts")
reread = spark.read.parquet("output/accounts")
print(f"Rows read back from Parquet: {reread.count()}")

spark.stop()
print("✅ Spark is working")
