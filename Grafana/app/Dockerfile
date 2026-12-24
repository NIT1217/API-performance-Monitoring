
# Use a lightweight Python 3.11 image
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy main.py from the local app folder into /app
COPY app/main.py .

# Copy the requirements file into /app
COPY requirements.txt .

# Install all dependencies listed in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Start the FastAPI application using Uvicorn
# main:app refers to main.py and the FastAPI app object
# 0.0.0.0 allows external access to the container
# 8000 is the application port
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
