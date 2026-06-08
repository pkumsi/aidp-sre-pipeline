from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp

spark = (
    SparkSession.builder
    .appName("aidp-sre-iceberg-pipeline")
    .config("spark.sql.catalog.demo", "org.apache.iceberg.spark.SparkCatalog")
    .config("spark.sql.catalog.demo.type", "hadoop")
    .config("spark.sql.catalog.demo.warehouse", "s3a://warehouse/")
    .config("spark.sql.catalog.demo.io-impl", "org.apache.iceberg.aws.s3.S3FileIO")
    .config("spark.sql.catalog.demo.s3.endpoint", "http://minio.data-platform.svc.cluster.local:9000")
    .config("spark.sql.catalog.demo.s3.path-style-access", "true")
    .config("spark.sql.catalog.demo.s3.access-key-id", "minio")
    .config("spark.sql.catalog.demo.s3.secret-access-key", "minio123")
    .config("spark.sql.catalog.demo.client.region", "us-east-1")
    .config("spark.hadoop.fs.s3a.endpoint", "http://minio.data-platform.svc.cluster.local:9000")
    .config("spark.hadoop.fs.s3a.access.key", "minio")
    .config("spark.hadoop.fs.s3a.secret.key", "minio123")
    .config("spark.hadoop.fs.s3a.path.style.access", "true")
    .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false")
    .config("spark.hadoop.fs.s3a.aws.credentials.provider", "org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider")
    .getOrCreate()
)

df = spark.read.option("header", "true").csv("/opt/spark/data/sample_events.csv")
df = df.withColumn("processed_at", current_timestamp())

spark.sql("CREATE DATABASE IF NOT EXISTS demo.events_db")

df.writeTo("demo.events_db.user_events").createOrReplace()

print("Successfully wrote events to Iceberg table in MinIO")

spark.stop()
