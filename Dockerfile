# Use an official Python runtime as a base image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /app

# Copy requirements file and install dependencies
COPY requirements.txt .

# Install Python dependencies
RUN pip install -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the FastAPI application port
EXPOSE 8000

# Run the application using uvicorn
CMD ["uvicorn", "run:app", "--host", "0.0.0.0", "--port", "8000"]


### build docker image
# docker build -t myapp .  
### runnig container command
# docker run -p 8000:8000 myapp