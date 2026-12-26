# StudyCloud Assistant

StudyCloud Assistant is a student software project that helps learners plan
focused study sessions and review flashcards using a simple spaced-repetition
system. It is intentionally small, dependency-free, and easy to deploy on a
single cloud server or container platform.

## Features

- Prioritizes unfinished study tasks by importance, deadline, and duration.
- Builds a daily study plan that fits the time available.
- Schedules flashcard reviews with a five-box Leitner system.
- Exposes a small HTTP API and a health-check endpoint.
- Includes unit tests, Docker support, and GitHub Actions CI.
- Documents a practical AWS deployment architecture.

## Quick start

Requirements: Python 3.11 or newer. No third-party packages are required.

```bash
python -m app.main
```

Then open <http://localhost:8000> or call the API:

```bash
curl http://localhost:8000/health
curl "http://localhost:8000/api/plan?minutes=120"
curl http://localhost:8000/api/flashcards/due
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Run with Docker

```bash
docker build -t studycloud-assistant .
docker run --rm -p 8000:8000 studycloud-assistant
```

## Project structure

```text
app/
  core.py       Study-plan and flashcard logic
  main.py       Dependency-free HTTP API
tests/
  test_core.py  Unit tests
docs/
  AWS_ARCHITECTURE.md
Dockerfile
```

## AWS deployment idea

For a coursework demonstration, the container can run on Amazon Lightsail or
Amazon ECS with AWS Fargate. Amazon RDS or DynamoDB can replace the in-memory
sample data, Amazon S3 can store uploaded study files, and Amazon CloudWatch
can collect logs and health metrics. See
[`docs/AWS_ARCHITECTURE.md`](docs/AWS_ARCHITECTURE.md).

## Roadmap

- User accounts and persistent storage
- Course and semester management
- Calendar export
- Persian and English user interface
- Optional AI-generated quiz questions from student notes

## License

MIT
