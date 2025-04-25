from google.cloud import tasks_v2

def get_task_details(task_name):
    """Gets the details of a Cloud Task by its name."""

    client = tasks_v2.CloudTasksClient()

    try:
        task = client.get_task(name=task_name)
        print(f"Task details: {task}")
        return task
    except Exception as e:
        print(f"Error getting task details: {e}")
        return None

# Example usage:
task_name = "projects/pid--mothers-day/locations/us-central1/queues/queue--place-order-loop/tasks/7294002751477476332"
task_name = "projects/pid--mothers-day/locations/us-central1/queues/queue--place-order-loop/tasks/463876210334729031"
task_details = get_task_details(task_name)

if task_details:
    # Access task attributes
    print(f"Task name: {task_details.name}")
    print(f"Task HTTP method: {task_details.http_request.http_method}")
    print(f"Task URL: {task_details.http_request.url}")
    # ... and so on
