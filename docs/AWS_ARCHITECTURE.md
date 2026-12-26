# AWS Architecture

This document describes a realistic deployment path for StudyCloud Assistant.
It is a design document for a student project; it does not claim that the
application is currently deployed or affiliated with Amazon Web Services.

## Proposed architecture

```text
Student browser
      |
Amazon CloudFront / Application Load Balancer
      |
Amazon ECS on AWS Fargate (StudyCloud container)
      |                 |
Amazon DynamoDB      Amazon S3
(tasks/cards)        (study files)
      |
Amazon CloudWatch (logs, metrics, alarms)
```

## Service choices

- **Amazon ECS with AWS Fargate** runs the Docker container without managing
  servers.
- **Application Load Balancer** provides a stable HTTPS entry point and health
  checks against `/health`.
- **Amazon DynamoDB** stores users, tasks, and flashcards with on-demand
  capacity for unpredictable student usage.
- **Amazon S3** stores uploaded PDFs, images, and exported study plans.
- **AWS IAM** grants the application only the permissions it needs.
- **Amazon CloudWatch** collects logs and alerts on errors or high latency.
- **AWS Budgets** sends alerts before coursework spending grows unexpectedly.

## Lower-cost coursework option

For a short class demonstration, one Amazon Lightsail instance can run the
same Docker image. That option is simpler and easier to predict, while ECS
Fargate is the better path if the project later needs independent scaling.

## Security notes

- Store secrets in AWS Secrets Manager, never in Git.
- Use HTTPS and least-privilege IAM roles.
- Enable database backups and S3 versioning for important files.
- Add authentication before storing real student data.
