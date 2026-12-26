# Student Registration System (Flask + Docker + AWS EC2 + MongoDB Atlas)

A containerized Flask web application for managing student records (Create, Read, Update, Delete), built and deployed to **AWS EC2** via **Amazon ECR** and connected to a **MongoDB Atlas** cloud database.

**Live Demo:** http://3.95.223.180  
**GitHub Repository:** https://github.com/avinash-AKSingh/student-management  
**Author:** Avinash Kumar Singh (`avinash-AKSingh`)  
**Course:** Hero Vired — Postgraduate Program in Multi Cloud Architecture & DevOps + Agentic AI

---

## Architecture Overview

```text
User Browser (HTTP :80)
        │
        ▼
AWS EC2 (Amazon Linux) — Security Group: HTTP (80) & SSH (22)
        │
        ▼
Docker Container (`student-management`) — Port Mapping `80:5000`
  └─ Image pulled from Amazon ECR (`us-east-1`)
  └─ Flask App (`python app.py`) configured via runtime `--env-file ~/.env`
        │
        ▼
MongoDB Atlas (`Cluster0`, AWS Mumbai `ap-south-1`)
  └─ Database: `student_management`
  └─ Auth: SCRAM (`avisingh153_db_user`) + IP Access List (`3.95.223.180/32`)

Tech Stack
Application: Python 3.13, Flask, Flask-PyMongo, Certifi

Frontend: HTML templates (base.html, index.html, add_student.html, update_student.html)

Database: MongoDB Atlas (Cluster0, Replica Set — 3 nodes, AWS ap-south-1)

Containerization: Docker (Dockerfile, .dockerignore)

Cloud Infrastructure (AWS):

EC2: Hosts the running Docker container (3.95.223.180)

ECR: Private container registry (313134871381.dkr.ecr.us-east-1.amazonaws.com/student-management:latest)

IAM: Scoped credentials/role access for ECR image pull and deployment

CI/CD & Source Control: GitHub & GitHub Actions (.github/workflows/securegate.yml, securegate-summary.yml)

Repository Structure
student-management/
├── .github/
│   └── workflows/
│       ├── securegate.yml
│       └── securegate-summary.yml
├── screenshots/
├── templates/
│   ├── add_student.html
│   ├── base.html
│   ├── index.html
│   └── update_student.html
├── .dockerignore
├── .env.example
├── .gitignore
├── app.py
├── Dockerfile
├── LICENSE
├── README.md
└── requirements.txt

Environment Variables & Security Practices
No secrets, passwords, .env files, or .pem keys are committed to this repository.

Copy .env.example to .env for local or server runtime only.

Configure MONGO_URI using your Atlas connection string with <db_user> and <db_password> placeholders.

On EC2, supply credentials at runtime via --env-file ~/.env rather than baking them into the Docker image.

Restrict MongoDB Atlas Network Access to 3.95.223.180/32 and use avisingh153_db_user.

Deployment Workflow (Local → ECR → EC2)
1. Build & Push Docker Image to Amazon ECR
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin 313134871381.dkr.ecr.us-east-1.amazonaws.com

docker build -t student-management .
docker tag student-management:latest [313134871381.dkr.ecr.us-east-1.amazonaws.com/student-management:latest](https://313134871381.dkr.ecr.us-east-1.amazonaws.com/student-management:latest)
docker push [313134871381.dkr.ecr.us-east-1.amazonaws.com/student-management:latest](https://313134871381.dkr.ecr.us-east-1.amazonaws.com/student-management:latest)

2. Deploy Container on AWS EC2
ssh -i ~/Downloads/student-management-key.pem ec2-user@3.95.223.180

docker pull [313134871381.dkr.ecr.us-east-1.amazonaws.com/student-management:latest](https://313134871381.dkr.ecr.us-east-1.amazonaws.com/student-management:latest)
docker rm -f student-management
docker run -d \
  --name student-management \
  --restart unless-stopped \
  -p 80:5000 \
  --env-file ~/.env \
  [313134871381.dkr.ecr.us-east-1.amazonaws.com/student-management:latest](https://313134871381.dkr.ecr.us-east-1.amazonaws.com/student-management:latest)

3. Verify Deployment
docker ps && curl -s -o /dev/null -w "%{http_code}\n" http://localhost:80

Expected result: student-management is Up ... (healthy) on 0.0.0.0:80->5000/tcp and returns HTTP 200.

AWS IAM & Security Group Checklist
IAM: Scoped ECR push/pull access locally and read/pull access on EC2.

EC2 Security Group Inbound Rules: HTTP (80) from 0.0.0.0/0; SSH (22) restricted to your admin IP.

MongoDB Atlas Network Access: 3.95.223.180/32 active for Cluster0.

Deployment Proof (Screenshots)
1. Live Application (http://3.95.223.180)
2. Container Health & HTTP 200 Check
3. MongoDB Atlas Setup
Cluster0 Paused:

Cluster0 Ready (ap-south-1):

Database Users:

IP Access List:

Connection String Template:

Key Issues Resolved During Deployment
Missing MONGO_URI (ValueError): Passed runtime config via --env-file ~/.env on EC2 and removed the temporary local env file after scp.

Cluster0 paused: Resumed Cluster0 in ap-south-1 before deploying.

Connection refused: Added 3.95.223.180/32 to the Atlas IP Access List.

Browser timeout: Verified 80:5000 container port mapping and EC2 HTTP port 80.

Local Development
git clone [https://github.com/avinash-AKSingh/student-management.git](https://github.com/avinash-AKSingh/student-management.git)
cd student-management
python -m venv venv
pip install -r requirements.txt
python app.py

License
This project is licensed under the terms of the LICENSE file in this repository.