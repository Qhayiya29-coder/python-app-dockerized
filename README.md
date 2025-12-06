# Python Calculator - Docker Containerization Project

## Description

This project contains a simple console-based calculator application that has been containerized using Docker. The calculator performs basic arithmetic operations including addition, subtraction, multiplication, division, and exponentiation. The application runs in an interactive Docker container using PyPy for enhanced performance.

## Features

- **Basic Arithmetic Operations**: Add, subtract, multiply, divide, and power operations
- **Menu-Driven Interface**: User-friendly console interface with clear menu options
- **Input Validation**: Handles invalid inputs gracefully with error messages
- **Error Handling**: Prevents division by zero and validates numeric inputs
- **Continuous Operation**: Runs continuously until the user chooses to exit
- **Dockerized**: Fully containerized application using PyPy base image
- **Interactive Mode**: Supports interactive input/output through Docker

## Prerequisites

Before you begin, ensure you have the following installed on your system:

- **Docker**: Docker Desktop (for Windows/Mac) or Docker Engine (for Linux)
  - Download from: https://www.docker.com/products/docker-desktop
  - Verify installation: `docker --version`

## Testing Locally

Before building the Docker image, you can test the calculator locally:

1. Navigate to the project directory:
   ```bash
   cd calculator_docker
   ```

2. Run the calculator directly with Python:
   ```bash
   python calculator.py
   ```

3. Test all operations to ensure everything works correctly.

## Building the Docker Image

To build the Docker image for the calculator application:

1. Open a terminal/command prompt in the `calculator_docker` directory.

2. Build the Docker image:
   ```bash
   docker build -t calculator-app ./
   ```

3. Verify the image was created:
   ```bash
   docker images
   ```

   You should see `calculator-app` in the list of images.

## Running the Container

To run the calculator in a Docker container, use the following command:

```bash
docker run -i calculator-app
```

**Important**: The `-i` flag (interactive mode) is **required** for this application because it needs to accept user input from the console. Without this flag, the application will not be able to receive your input.

The calculator will start and display the welcome message and menu. You can then interact with it normally.

## Publishing to Docker Hub

To share your calculator application on Docker Hub, follow these steps:

### Step 1: Create a Docker Hub Repository

1. Go to https://hub.docker.com/
2. Sign up or log in to your Docker Hub account
3. Click on "Create Repository"
4. Name it `calculator-app` (or your preferred name)
5. Set visibility to Public or Private as desired
6. Click "Create"

### Step 2: Tag Your Image

Tag your local image with your Docker Hub username:

```bash
docker tag calculator-app [your-username]/calculator-app
```

Replace `[your-username]` with your actual Docker Hub username.

Example:
```bash
docker tag calculator-app johndoe/calculator-app
```

### Step 3: Login to Docker Hub

Authenticate with Docker Hub:

```bash
docker login
```

Enter your Docker Hub username and password when prompted.

### Step 4: Push to Docker Hub

Push your image to Docker Hub:

```bash
docker push [your-username]/calculator-app
```

Replace `[your-username]` with your actual Docker Hub username.

Example:
```bash
docker push johndoe/calculator-app
```

After pushing, your image will be available at:
`https://hub.docker.com/r/[your-username]/calculator-app`

## Testing on Docker Playground

Docker Playground is an online environment where you can test Docker containers without installing Docker locally.

### Step-by-Step Instructions:

1. **Access Docker Playground**:
   - Go to https://labs.play-with-docker.com/
   - Click "Start" to begin a session

2. **Create an Instance**:
   - Click "+ ADD NEW INSTANCE" to create a new virtual machine

3. **Pull Your Image**:
   - In the terminal, pull your Docker image:
     ```bash
     docker pull [your-username]/calculator-app
     ```

4. **Run the Container**:
   - Run the calculator with interactive mode:
     ```bash
     docker run -i [your-username]/calculator-app
     ```

5. **Test the Calculator**:
   - Interact with the calculator as you would locally
   - Test various operations to verify functionality

6. **Exit**:
   - Type `6` to exit the calculator
   - The session will automatically expire after a period of inactivity

## Project Structure

```
calculator_docker/
│
├── calculator.py          # Main calculator application
├── Dockerfile             # Docker configuration file
├── requirements.txt       # Python dependencies (empty - uses stdlib)
├── README.md              # This documentation file
└── docker1.txt            # Docker Hub repository information
```

## Troubleshooting

### Issue: "docker: command not found"
**Solution**: Docker is not installed or not in your PATH. Install Docker Desktop and ensure it's running.

### Issue: "Cannot connect to the Docker daemon"
**Solution**: Docker Desktop is not running. Start Docker Desktop application.

### Issue: Calculator doesn't accept input when running
**Solution**: Make sure you're using the `-i` flag: `docker run -i calculator-app`. The interactive flag is required for user input.

### Issue: "Error: Cannot divide by zero"
**Solution**: This is expected behavior. The calculator correctly prevents division by zero.

### Issue: "Invalid input! Please enter a valid number."
**Solution**: Enter a numeric value (integers or decimals). The calculator validates all inputs.

### Issue: Image build fails
**Solution**: 
- Ensure you're in the correct directory (`calculator_docker`)
- Check that `calculator.py` exists in the directory
- Verify the Dockerfile syntax is correct

### Issue: Cannot push to Docker Hub
**Solution**:
- Verify you're logged in: `docker login`
- Check that the repository name matches your Docker Hub username
- Ensure the repository exists on Docker Hub

## Note on Interactive Mode

The `-i` (interactive) flag is **essential** for this application. It allows the container to:
- Accept input from the terminal
- Display output to the terminal
- Maintain an interactive session with the user

Without this flag, the application will start but won't be able to receive your input, making it appear unresponsive.

## Author Information

**Project**: Python Calculator - Docker Containerization  
**Purpose**: Educational project demonstrating Docker containerization  
**Base Image**: PyPy (latest)  
**Language**: Python 3

---

For questions or issues, please refer to the troubleshooting section above or consult Docker documentation.




