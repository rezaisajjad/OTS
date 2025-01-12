# Use an official Python runtime as a base image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /app

# Copy requirements file and install dependencies
COPY requirements.txt .

# Install Python dependencies
RUN pip install -r requirements.txt
RUN pip install psycopg2-binary==2.9.10
# RUN pip install psycopg2==2.9.10
# RUN pip install cryptography

# Copy the rest of the application code
COPY . .

# Run the application using uvicorn, using the PORT environment variable
CMD ["python", "run.py"]

### build docker image
# docker build -t myapp .  
### runnig container command
# docker run -p 8000:8000 myapp