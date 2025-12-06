# Use PyPy as the base image for better performance
FROM pypy:latest

# Set the working directory inside the container
WORKDIR /app

# Copy all files from the current directory to /app in the container
COPY . /app

# Run the calculator application when the container starts
CMD python calculator.py




