from pathlib import Path

from src.kubernetes.cluster_inventory import (
    get_namespaces,
    get_pods
)

from src.kubernetes.compliance_audit import (
    check_resource_limits,
    check_privileged_containers,
    check_required_labels
)

from src.utils.report_generator import (
    generate_json_report
)


# -----------------------------
# Inventory
# -----------------------------

namespaces = get_namespaces()

print(
    "Namespaces"
)

print(
    "---------------------"
)

for namespace in namespaces:

    print(namespace)


pods = get_pods()

print(
    "\nPods"
)

print(
    "---------------------"
)

for pod in pods:

    print(
        f"name: {pod['name']}, "
        f"namespace: {pod['namespace']}"
    )


# -----------------------------
# Compliance Checks
# -----------------------------

resource_findings = (
    check_resource_limits()
)

privileged_findings = (
    check_privileged_containers()
)

label_findings = (
    check_required_labels()
)


print(
    "\nCompliance Findings"
)

print(
    "---------------------"
)

for finding in resource_findings:

    print(
        f"{finding['pod']} "
        f"({finding['namespace']}) "
        f"- {finding['finding']}"
    )


for finding in privileged_findings:

    print(
        f"{finding['pod']} "
        f"({finding['namespace']}) "
        f"- {finding['finding']}"
    )


for finding in label_findings:

    print(
        f"{finding['pod']} "
        f"({finding['namespace']}) "
        f"- {finding['finding']}"
    )

# -----------------------------
# Compliance Summary
# -----------------------------

total_findings = (

    len(resource_findings)

    + len(privileged_findings)

    + len(label_findings)

)

pods_scanned = len(pods)

possible_checks = pods_scanned * 3


if possible_checks == 0:

    compliance_score = 100.0

else:

    compliance_score = round(

        (
            (possible_checks - total_findings)
            / possible_checks
        ) * 100,

        1

    )


if compliance_score >= 90:

    rating = "Excellent"

elif compliance_score >= 75:

    rating = "Good"

elif compliance_score >= 50:

    rating = "Needs Improvement"

else:

    rating = "Critical"


print(
    "\nCompliance Summary"
)

print(
    "---------------------"
)

print(
    f"Pods Scanned: {pods_scanned}"
)

print(
    f"Total Findings: {total_findings}"
)

print(
    f"Compliance Score: {compliance_score}%"
)

print(
    f"Compliance Rating: {rating}"
)

# -----------------------------
# Summary Report
# -----------------------------

results = {

    "namespaces_scanned": len(
        namespaces
    ),

    "pods_scanned": pods_scanned,

    "resource_limit_findings": len(
        resource_findings
    ),

    "privileged_container_findings": len(
        privileged_findings
    ),

    "missing_label_findings": len(
        label_findings
    ),

    "total_findings": total_findings,

    "compliance_score": compliance_score,

    "compliance_rating": rating

}


project_root = (
    Path(__file__).resolve().parent
)

generate_json_report(

    results,

    project_root
    / "reports"
    / "compliance_report.json"

)