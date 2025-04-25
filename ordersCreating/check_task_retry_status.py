from google.cloud import tasks_v2
import datetime

def check_task_retry_status(project, location, queue, task_name):
    """Checks if a Cloud Task has retries remaining."""
    client = tasks_v2.CloudTasksClient()
    task = client.get_task(name=task_name)

    # Assume you have the retry configuration for the queue
    # retry_config = get_queue_retry_config(project, location, queue)

    max_attempts = 5  # Replace with the actual maxAttempts from your queue config
    max_retry_duration = datetime.timedelta(minutes=30)  # Example duration

    dispatch_count = task.dispatch_count

    can_retry = dispatch_count < max_attempts

    print(f"Task: {task_name}")
    print(f"Dispatch Count: {dispatch_count}")
    print(f"Can Retry: {can_retry}")
    

project_id = "pid--mothers-day"
location   = "us-central1"
queue_name = "queue--place-order-loop"
task       = "projects/pid--mothers-day/locations/us-central1/queues/queue--place-order-loop/tasks/6782074265522262695"

check_task_retry_status(project_id, location, queue_name, task)

# The google.api_core.exceptions.NotFound: 404 Requested entity was not found. error indicates that the Cloud Task you're trying to retrieve using client.get_task() does not exist. This means that the task with the name projects/pid--mothers-day/locations/us-central1/queues/queue--place-order-loop/tasks/6782074265522262695 is no longer in the queue.

# As discussed earlier, Cloud Tasks typically delete tasks automatically after they are successfully completed (or after they have been retried and have failed permanently).

# Here's how to troubleshoot:

# Verify Task Name: Double-check that you are providing the correct task name to client.get_task() . It's easy to make a mistake when copying or pasting long strings.
# Check Task Completion: As the error suggests the task may not be available because it was completed. Check the Cloud Function logs to see whether the task was successful.
# Consider a Delay: While less likely, the function may not have been created immediately. If you create the task in one function, and retrieve it in another right away, there might be some issues.
# Since Cloud Tasks are usually automatically deleted upon completion, and the 404 is expected, there isn't an actionable step.