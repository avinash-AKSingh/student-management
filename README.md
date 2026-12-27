# Student Registration System (Flask + Docker + AWS EC2 + MongoDB Atlas)

Live Demo: http://3.95.223.180
Repo: https://github.com/avinash-AKSingh/student-management

## Architecture Overview

Developer Push (main) -> GitHub Actions -> pytest -> Docker Build (SHA) -> Amazon ECR -> SSH Deploy to EC2 (3.95.223.180) -> /health Gate -> SMTP Email

## Tech Stack

- Flask, Python 3.13, Flask-PyMongo, Certifi
- pytest, Docker, AWS EC2, Amazon ECR, IAM, MongoDB Atlas (Cluster0, ap-south-1)

## AWS Prerequisites & Secrets

- ECR: student-management (us-east-1), EC2: Amazon Linux (3.95.223.180) with IAM ECR-pull role, Atlas: Cluster0 (ap-south-1, 3.95.223.180/32)
- GitHub Secrets: AWS creds/role, EC2_HOST, EC2_USER, EC2_SSH_KEY, SMTP settings (no .env or .pem in repo)
- Deploy Method: SSH over EC2_SSH_KEY for direct container replacement and /health verification

## Pipeline & Notifications

- Stages (on push to main): Checkout -> pip install -> pytest (gates build/deploy) -> Docker build (commit SHA) -> Push to ECR -> SSH deploy & replace container -> /health check -> Email
- Emails: Success includes SHA, branch, image tag, EC2 target, run link; Failure includes failed stage, SHA, branch, run link

## Manual Deploy & Evidence

- Manual: docker build/tag <SHA> -> push ECR -> ssh ec2-user@3.95.223.180 -> pull/stop/rm/run --env-file ~/.env -> curl /health
- Screenshots: 9 files in screenshots/ (app, health check, Atlas states, user, IP allowlist, URI template)
- Vlearn checklist: repo link, workflow yml, pytest suite, green run + success email, failing run + failure email, repo-link doc
