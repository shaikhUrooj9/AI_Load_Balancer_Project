# AI-Based Intelligent Cloud Load Balancer

## Project Overview

This project is a simulation-based research project developed for the course:

**Cloud Computing **

The system simulates an intelligent cloud load balancing environment using Python. Traditional load balancing techniques such as Round Robin and FCFS often fail during heavy traffic conditions because they do not consider server load dynamically.

This project introduces an AI-based smart scheduling mechanism that automatically distributes tasks to low-load servers, predicts overload conditions, and performs auto scaling by creating new virtual machines when required.

---

# Project Objectives

The main objectives of this project are:

- Simulate cloud server environments
- Implement intelligent load balancing
- Reduce response time
- Improve resource utilization
- Prevent server overload
- Implement auto scaling mechanism
- Compare traditional and AI-based approaches

---

# Problem Statement

Traditional cloud load balancing algorithms are inefficient during high traffic conditions because they:

- Ignore real-time server load
- Increase response time
- Cause server overload
- Waste computing resources
- Lack intelligent prediction systems

This project solves these problems using a smart AI-based load balancing simulation.

---

# Features

## Basic Features

- Multiple cloud servers simulation
- Task allocation system
- CPU usage monitoring
- Response time calculation
- Dynamic request handling

## Novel Features

- AI-based smart scheduling
- Auto scaling mechanism
- Overload prediction
- Dynamic traffic shifting
- Intelligent server selection

---

# Technologies Used

## Programming Language
- Python

## Libraries
- matplotlib
- random
- time
- numpy (optional)

## Tools
- VS Code / PyCharm
- GitHub
- Command Prompt

---

# Project Structure

```bash
AI_Load_Balancer_Project/
│
├── main.py
├
├── README.md
├── report.docx
├── presentation.pptx
├── screenshots/graph
└
```

---

# System Workflow

1. User sends requests to cloud system
2. Load balancer checks server load
3. Task is assigned to lowest load server
4. If server load exceeds threshold:
   - Auto scaling creates new VM/server
5. System processes requests
6. Results and graphs are generated

---

# Algorithm

## Smart Load Balancing

```python
if server_load > threshold:
    move_task_to_low_load_server()
```

## Auto Scaling

```python
if users > max_limit:
    create_new_virtual_machine()
```

---

# Installation

## Step 1: Clone Repository

```bash
 git remote add origin https://github.com/shaikhUrooj9/AI_Load_Balancer_Project.git
```

## Step 2: Open Project Folder

```bash
cd AI_Load_Balancer_Project
```

## Step 3: Install Required Libraries

```bash
pip install matplotlib numpy flask
```

---

# Running the Project

Run the main simulation file:

```bash
python load_balancer.py
```

---

# Expected Output

The system will display:

- Server load distribution
- CPU utilization
- Task allocation
- Response time
- Auto scaling events
- Performance graphs

---

# Result Analysis

The AI-based load balancer shows:

- Reduced response time
- Better CPU utilization
- Balanced server traffic
- Improved throughput
- Efficient resource allocation

Compared to traditional Round Robin scheduling, the proposed system performs better during heavy traffic conditions.

---

# Graphs Included

- Server Load Graph
- CPU Utilization Graph
- Response Time Comparison
- Resource Allocation Graph
- Auto Scaling Activity Graph

---

# Research Contribution

This project introduces:

- Dynamic server allocation
- Intelligent traffic shifting
- AI-based overload prediction
- Automatic VM creation system

These features improve cloud performance and resource efficiency.

---

# Future Improvements

Future enhancements may include:

- Machine Learning prediction models
- Real-time cloud integration
- Energy optimization
- Fault tolerance system
- Security attack detection
- Docker container simulation

---

# Applications

This project can be applied in:

- Cloud Computing Systems
- Data Centers
- Distributed Computing
- Smart Resource Scheduling
- Virtualized Environments
- AI-based Infrastructure Management

---

# Conclusion

This project successfully demonstrates an AI-based intelligent cloud load balancing simulation using Python. The system dynamically manages cloud traffic, prevents overload conditions, and improves performance through smart scheduling and auto scaling mechanisms.

The proposed approach provides better efficiency than traditional load balancing techniques and represents a practical implementation of cloud computing concepts.

---
 
#  github link 
https://github.com/shaikhUrooj9/AI_Load_Balancer_Project.git

---
# Author

Urooj Fatima

---

# License

This project is developed for educational and research purposes only.
