FROM apache/spark:python3

USER root

WORKDIR /opt/spark

COPY spark-job/main.py /opt/spark/main.py
COPY data/sample_events.csv /opt/spark/data/sample_events.csv

USER 185
