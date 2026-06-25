from kubernetes import client, config

config.load_kube_config()

v1 = client.CoreV1Api()


def check_resource_limits():

    findings = []

    pods = v1.list_pod_for_all_namespaces()

    for pod in pods.items:

        for container in pod.spec.containers:

            if not container.resources.limits:

                findings.append({

                    "pod": pod.metadata.name,

                    "namespace": pod.metadata.namespace,

                    "container": container.name,

                    "finding": "Missing resource limits"

                })

            if not container.resources.requests:

                findings.append({

                    "pod": pod.metadata.name,

                    "namespace": pod.metadata.namespace,

                    "container": container.name,

                    "finding": "Missing resource requests"

                })

    return findings


def check_privileged_containers():

    findings = []

    pods = v1.list_pod_for_all_namespaces()

    for pod in pods.items:

        for container in pod.spec.containers:

            security_context = (
                container.security_context
            )

            if (
                security_context
                and
                security_context.privileged
            ):

                findings.append({

                    "pod": pod.metadata.name,

                    "namespace": pod.metadata.namespace,

                    "container": container.name,

                    "finding": "Privileged container"

                })

    return findings


def check_required_labels():

    findings = []

    required_labels = [
        "owner",
        "environment"
    ]

    pods = v1.list_pod_for_all_namespaces()

    for pod in pods.items:

        labels = pod.metadata.labels or {}

        for label in required_labels:

            if label not in labels:

                findings.append({

                    "pod": pod.metadata.name,

                    "namespace": pod.metadata.namespace,

                    "finding": f"Missing label: {label}"

                })

    return findings