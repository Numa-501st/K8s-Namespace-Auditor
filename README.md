# ☸️ Kubernetes Namespace Auditor

A Python-based Kubernetes auditing tool that scans clusters for common security and governance issues.

The tool connects directly to a Kubernetes cluster using the Kubernetes Python client and generates compliance findings alongside a JSON compliance report.

---

## 🚀 Features

### 📦 Cluster Inventory

- Discover Kubernetes namespaces
- Discover pods across all namespaces

### 🔒 Compliance Auditing

- Detect missing CPU and memory resource limits
- Detect missing resource requests
- Detect privileged containers
- Validate required labels
- Generate compliance findings

### 📊 Compliance Reporting

- Calculate cluster compliance score
- Generate compliance rating
- Export audit results to JSON

---

## 🛠️ Technologies Used

- Python 3
- Kubernetes Python Client
- Minikube
- JSON

---

## 📁 Project Structure

```text
kubernetes-namespace-auditor/

├── auditor.py
│
├── reports/
│   └── compliance_report.json
│
├── src/
│   ├── kubernetes/
│   │   ├── cluster_inventory.py
│   │   └── compliance_audit.py
│   │
│   └── utils/
│       └── report_generator.py
│
└── README.md
```

---

## ▶️ Usage

Run the auditor:

```bash
python3 auditor.py
```

---

## 📋 Example Output

```text
Namespaces
---------------------
default
kube-system

Pods
---------------------
name: nginx
namespace: default

Compliance Summary
---------------------
Pods Scanned: 8
Total Findings: 26
Compliance Score: 18.8%
Compliance Rating: Critical
```

---

## 📄 Example Report

```json
{
    "generated_at": "2026-06-26 10:30:00",
    "results": {
        "namespaces_scanned": 4,
        "pods_scanned": 8,
        "resource_limit_findings": 10,
        "privileged_container_findings": 0,
        "missing_label_findings": 16,
        "total_findings": 26,
        "compliance_score": 18.8,
        "compliance_rating": "Critical"
    }
}
```

---

## 🔮 Future Improvements

- Namespace-level compliance scoring
- HTML dashboard reporting
- Kubernetes Deployment auditing
- SecurityContext validation
- NetworkPolicy auditing
- Pod Security Standards checks
- Helm chart validation
- CI/CD pipeline integration
- Slack / Teams notifications
- Multi-cluster support

---

## 🎯 Purpose

This project was created to strengthen Python automation skills while applying Kubernetes governance, security, and platform engineering concepts commonly encountered in modern DevSecOps environments.