![Kubernetes](https://img.shields.io/badge/Kubernetes-1.33-blue)
![Spark](https://img.shields.io/badge/Apache_Spark-4.1-orange)
![Iceberg](https://img.shields.io/badge/Apache_Iceberg-1.11-blue)
![Prometheus](https://img.shields.io/badge/Prometheus-Monitoring-red)
![Grafana](https://img.shields.io/badge/Grafana-Dashboard-orange)

# AIDP SRE Pipeline

Production-style Data Platform Reliability project built using Apache Spark, Apache Iceberg, MinIO, Kubernetes, Prometheus, Grafana, and GitHub Actions.

This project simulates a modern data platform where Spark workloads generate Iceberg snapshots stored in object storage, while observability and reliability layers continuously monitor data freshness and pipeline health.

---

## Overview

The goal of this project is to demonstrate core Data Platform and Site Reliability Engineering concepts:

* Distributed data processing with Apache Spark
* Open table formats using Apache Iceberg
* Object storage using MinIO (S3-compatible)
* Kubernetes-native workload execution
* Data freshness monitoring and reliability metrics
* Prometheus-based observability
* Grafana dashboards and alerting
* CI validation using GitHub Actions

---

## Architecture

```text
                ┌─────────────────┐
                │ sample_events.csv│
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Apache Spark    │
                │ Kubernetes Job  │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Apache Iceberg  │
                │ Lakehouse Table │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ MinIO           │
                │ Object Storage  │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Metrics Exporter│
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Prometheus      │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Grafana         │
                └─────────────────┘
```

---

## Reliability Features

### Pipeline Freshness Monitoring

The metrics exporter continuously monitors Iceberg metadata and exposes:

| Metric                              | Description                                        |
| ----------------------------------- | -------------------------------------------------- |
| pipeline_last_snapshot_time_seconds | Timestamp of latest Iceberg snapshot               |
| pipeline_freshness_age_seconds      | Seconds since last successful snapshot             |
| pipeline_health_status              | Pipeline health indicator (1 = healthy, 0 = stale) |

---

### Failure Detection

A pipeline is considered healthy when:

```text
freshness_age < 300 seconds
```

When Spark jobs stop running:

* Snapshot age increases
* Health status changes from 1 → 0
* Grafana dashboard immediately reflects degradation
* Prometheus alert rules can trigger notifications

---

## Technology Stack

### Data Platform

* Apache Spark
* Apache Iceberg
* MinIO

### Platform Engineering

* Docker
* Kubernetes (Kind)
* Helm

### Observability

* Prometheus
* Grafana

### DevOps

* GitHub Actions
* CI Validation Pipeline

---

## Demo Scenario

### Healthy State

```text
Pipeline Health: Healthy
Freshness Age: 8 seconds
Last Snapshot: Just now
```

### Stale State

```text
Pipeline Health: Stale
Freshness Age: 2500+ seconds
Last Snapshot: 40+ minutes ago
```

This demonstrates a complete end-to-end reliability workflow for detecting stale data pipelines.

---

## What I Learned

Building this project provided hands-on experience with:

* Running Spark workloads on Kubernetes
* Managing Iceberg tables and snapshots
* Integrating object storage systems
* Debugging distributed systems failures
* Designing data freshness SLIs
* Implementing observability and monitoring
* Creating production-style reliability dashboards

---

## Future Enhancements

* Kafka streaming ingestion
* Airflow orchestration
* dbt transformations
* Alertmanager integrations
* GitHub Actions deployment automation
* Helm chart packaging
* Automated SLO reporting

---

## Screenshots

Add screenshots of:

## Screenshots

### Spark Job Execution

The Spark job reads event data, writes it to an Iceberg table, and commits snapshots to MinIO object storage.

![Spark Job Execution](screenshots/spark-job-execution.png)

### Healthy Pipeline State

![Grafana Dashboard](screenshots/graphana-healthy.png)

### Stale Pipeline State

![Grafana Dashboard](screenshots/graphana-stale.png)

### Iceberg Metadata Stored in MinIO

![MinIO Metadata](screenshots/minio-v1.png)

### Custom Prometheus Metrics

![Prometheus Metrics](screenshots/prometheus-query.png)
![Prometheus Metrics](screenshots/prometheus-alert.png)

---

## License

MIT
