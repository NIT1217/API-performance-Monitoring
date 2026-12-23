
from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

# Create an instance of the FastAPI application
app = FastAPI()


# Instrumentator acts as a bridge between our FastAPI application
# and Prometheus by collecting HTTP request metrics.
#
# instrument(app) -> Enables instrumentation for the FastAPI app.
# expose(app)     -> Exposes the collected metrics through the /metrics endpoint.
Instrumentator().instrument(app).expose(app)


# Define a GET endpoint at /home
@app.get('/home')
def home():

    # Return a JSON response when the /home endpoint is accessed
    return {'message': 'Prometheus Demo'}

