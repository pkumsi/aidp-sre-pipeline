import time
import boto3
from flask import Flask, Response

app = Flask(__name__)

s3 = boto3.client(
    "s3",
    endpoint_url="http://minio.data-platform.svc.cluster.local:9000",
    aws_access_key_id="minio",
    aws_secret_access_key="minio123",
)

BUCKET = "warehouse"
METADATA_PREFIX = "events_db/user_events/metadata/"


def get_last_snapshot_time():
    try:
        response = s3.list_objects_v2(Bucket=BUCKET, Prefix=METADATA_PREFIX)

        if "Contents" not in response:
            return 0

        metadata_files = [
            obj for obj in response["Contents"]
            if obj["Key"].endswith(".metadata.json")
        ]

        if not metadata_files:
            return 0

        latest = max(metadata_files, key=lambda x: x["LastModified"])
        return int(latest["LastModified"].timestamp())

    except Exception:
        return 0


@app.route("/metrics")
def metrics():
    now = int(time.time())
    last_snapshot_time = get_last_snapshot_time()

    if last_snapshot_time == 0:
        freshness_age = 999999
        health_status = 0
    else:
        freshness_age = now - last_snapshot_time
        health_status = 1 if freshness_age < 300 else 0

    output = f"""
# HELP pipeline_last_snapshot_time_seconds Last successful Iceberg snapshot timestamp
# TYPE pipeline_last_snapshot_time_seconds gauge
pipeline_last_snapshot_time_seconds {last_snapshot_time}

# HELP pipeline_freshness_age_seconds Seconds since last successful Iceberg snapshot
# TYPE pipeline_freshness_age_seconds gauge
pipeline_freshness_age_seconds {freshness_age}

# HELP pipeline_health_status Pipeline health status: 1 healthy, 0 stale or failed
# TYPE pipeline_health_status gauge
pipeline_health_status {health_status}
"""

    return Response(output, mimetype="text/plain")


@app.route("/")
def home():
    return "AIDP SRE Metrics Exporter is running\n"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
