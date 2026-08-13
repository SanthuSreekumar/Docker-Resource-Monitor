# Docker Resource Monitor

A simple Linux system resource monitoring application built with Python, Flask, PostgreSQL, Docker, and Docker Compose.

The application collects CPU, RAM, and disk usage, stores the readings in PostgreSQL, and displays them through a simple web dashboard.

## Features

- CPU usage monitoring
- RAM usage monitoring
- Disk usage monitoring
- PostgreSQL storage for collected metrics
- Recent readings history
- SAFE, HIGH, and CRITICAL status
- Automatic dashboard refresh
- Dockerized Flask application
- Separate PostgreSQL container
- Persistent database storage

## How It Works

The monitoring application collects resource information from the Linux system.

Flask handles the web application and communicates with PostgreSQL to store and retrieve the collected data.

The dashboard displays the latest metrics and recent readings.

    Linux System
         |
         v
    Python Monitoring Code
         |
         v
    Flask Application
         |
         v
    PostgreSQL
         |
         v
    Web Dashboard

## Docker Setup

The application is divided into two Docker containers:

    Docker Compose
    |
    +-- Web Container
    |   +-- Python
    |   +-- Flask
    |   +-- Monitoring Application
    |
    +-- Database Container
        +-- PostgreSQL

The Flask application runs in the `web` container.

PostgreSQL runs separately in the `db` container.

Docker Compose connects the two containers so that the Flask application can communicate with the database.

A Docker volume is used to keep the PostgreSQL data even when the containers are stopped or recreated.

## Project Structure

    DockerResourceMonitor/
    |
    +-- app.py
    +-- Dockerfile
    +-- docker-compose.yml
    +-- requirements.txt
    +-- README.md
    +-- .gitignore
    |
    +-- templates/
        +-- index.html

## Technologies

- Python
- Flask
- PostgreSQL
- Docker
- Docker Compose
- HTML
- CSS
- Linux

## Requirements

Before running the project, make sure you have:

- Docker Desktop
- Git

Python, Flask, and PostgreSQL do not need to be installed separately for the Docker setup.

## Running the Project

### 1. Clone the repository

Use:

git clone <YOUR_GITHUB_REPOSITORY_URL>

### 2. Open the project directory

Use:

cd DockerResourceMonitor

### 3. Start the application

Use:

docker compose up -d

Docker Compose will start the Flask application and PostgreSQL database.

### 4. Check the containers

Use:

docker compose ps

Both the `web` and `db` services should show an `Up` status.

### 5. Open the dashboard

Open this address in your browser:

http://localhost:5000/

## Stopping the Project

To stop the application:

docker compose down

The containers will be stopped and removed, but the PostgreSQL data will remain in the Docker volume.

## Starting the Project Again

To start the application again:

docker compose up -d

The existing database data will still be available.

## Database

The application uses PostgreSQL with a database named:

resource_monitor

The main table is:

system_metrics

It stores:

- CPU usage
- RAM usage
- Disk usage
- Timestamp

Example:

    CPU Usage    RAM Usage    Disk Usage    Timestamp
    0.06%        12.14%       0.54%         2026-08-13 13:37:12

## Why Docker?

Docker is used to package and run the application in a separate environment.

Instead of requiring Python, Flask, PostgreSQL, and their configuration to be installed directly on the host machine, Docker runs the application and database in separate containers.

This makes the project easier to run on another machine that has Docker installed.

## What I Learned

Through this project, I learned how to:

- Collect system metrics using Python and Linux
- Build a basic web application with Flask
- Store application data using PostgreSQL
- Connect Flask to PostgreSQL
- Create a Docker image using a Dockerfile
- Run multiple containers using Docker Compose
- Connect containers through a Docker network
- Use Docker volumes for persistent database storage
- Build and run a containerized application

## Project Goal

The goal of this project was to take a basic Linux system monitoring script and turn it into a small web application using Flask, PostgreSQL, and Docker.

It also helped me understand how multiple services can work together inside a containerized application.
