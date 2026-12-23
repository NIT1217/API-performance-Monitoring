from locust import HttpUser, task, between
import json

# HttpUser represents a simulated user interacting with the API
class APIUser(HttpUser):

    # Specify the waiting time between consecutive tasks.
    # Each user waits for a random duration between 1 and 2 seconds.
    wait_time = between(1, 2)

    # Define a task to simulate a user calling the prediction API.
    # The default task weight is 1.
    @task
    def call_predict(self):

        # Define the input payload required by the predict endpoint.
        payload = {'feature1': 1.0, 'feature2': 2.0}

        # Send an HTTP POST request to the /predict endpoint.
        # json=payload automatically converts the dictionary into JSON
        # and sets the Content-Type header to application/json.
        self.client.post('/predict', json=payload)

    # Define a task to simulate a user accessing the home endpoint.
    # Weight 1 means this task has equal priority to call_predict.
    @task(1)
    def call_home(self):

        # Send an HTTP GET request to the root endpoint (/).
        # This simulates a user visiting the home page.
        self.client.get('/')



 