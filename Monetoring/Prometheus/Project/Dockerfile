
# Use Python 3.10 as the base image
FROM python:3.10

# Set the working directory inside the Docker container
WORKDIR /app

# Copy all files and folders from the local ./app directory
# into the /app directory inside the container
COPY ./app /app

# Install the required Python packages
RUN pip install fastapi uvicorn prometheus-fastapi-instrumentator

# Start the FastAPI application using Uvicorn
# main:app -> main.py file and app object
# --host 0.0.0.0 -> Make the application accessible outside the container
# --port 8000 -> Run the application on port 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
