from kubernetes import client, config


config.load_kube_config()

v1 = client.CoreV1Api()


def get_namespaces():

    namespaces = v1.list_namespace()

    namespace_list = []

    for namespace in namespaces.items:

        namespace_list.append(
            namespace.metadata.name
        )

    return namespace_list


def get_pods():

    pods = v1.list_pod_for_all_namespaces()

    pod_list = []

    for pod in pods.items:

        pod_list.append({

            "name": pod.metadata.name,

            "namespace": pod.metadata.namespace

        })

    return pod_list