# LinkedIn Post Generator

Generate LinkedIn posts about AI and Data Analytics with Amazon Bedrock, then send them to your email for manual posting.

The project supports:

- Local one-time runs
- Local scheduling
- AWS Lambda deployment
- Weekday automation at 10:00 AM
- Secrets Manager for production email credentials

## How It Works

1. Generate a topic with Amazon Bedrock
2. Generate a LinkedIn post for that topic
3. Check whether the topic was already used
4. Send the post to your email
5. Save the topic so it is not reused

Local runs store used topics in `topics.csv`.

AWS runs store used topics in DynamoDB and read email credentials from AWS Secrets Manager.

## Project Files

- `main.py`: local CLI entrypoint
- `lambda_handler.py`: AWS Lambda entrypoint
- `generate_topic.py`: topic generation
- `generate_post.py`: post generation
- `email_sender.py`: Gmail SMTP sender
- `topic_db.py`: local CSV or DynamoDB topic storage
- `secrets_config.py`: AWS Secrets Manager config loader
- `template.yaml`: SAM template for AWS deployment

## Requirements

- Python 3.12+
- AWS account with Bedrock access
- Gmail App Password for SMTP sending

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Environment Setup

Create a `.env` file from `.env.example` and fill in your values:

```env
EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
EMAIL_RECEIVER=your_email@gmail.com
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
TOPIC_STORE_BACKEND=csv
TOPIC_TABLE_NAME=linkedin-post-topics
```

Notes:

- Use a Gmail App Password, not your normal Gmail password
- `TOPIC_STORE_BACKEND=csv` is correct for local use
- In AWS, the Lambda uses DynamoDB and Secrets Manager instead

## Local Usage

Generate and send one post immediately:

```powershell
python main.py
```

Start the local scheduler:

```powershell
python main.py --schedule
```

Run only on weekdays at 10:00 AM:

```powershell
python main.py --schedule --weekdays
```

Use a custom schedule time:

```powershell
python main.py --schedule --time 14:30
```

Use multiple times in a day:

```powershell
python main.py --schedule --times 09:00 14:00 18:00
```

## AWS Deployment

This project can run on AWS Lambda with EventBridge Scheduler.

Production setup uses:

- Lambda for execution
- DynamoDB for topic history
- EventBridge Scheduler for timing
- Secrets Manager for email credentials

The default schedule is:

- Monday to Friday
- 10:00 AM
- `Asia/Kolkata`

Deploying with the provided PowerShell script:

```powershell
.\deploy.ps1 `
  -StackName linkedin-post-stack `
  -Region us-east-1 `
  -EmailSender your_email@gmail.com `
  -EmailPassword your_gmail_app_password `
  -EmailReceiver your_email@gmail.com `
  -Timezone Asia/Kolkata
```

If you prefer the detailed deployment notes, see [AWS_DEPLOYMENT.md](AWS_DEPLOYMENT.md).

## Production Security

For AWS production runs:

- Email credentials should live in AWS Secrets Manager
- Lambda should use IAM roles instead of long-lived AWS keys
- Local `.env` should never be committed

This repository already ignores:

- `.env`
- `topics.csv`
- generated deployment artifacts

## Schedule

The AWS scheduler currently uses:

- Expression: `cron(0 10 ? * MON-FRI *)`
- Timezone: `Asia/Kolkata`

That means the Lambda runs every Monday through Friday at 10:00 AM India time.

## Troubleshooting

- If Gmail login fails, generate a new App Password
- If Bedrock calls fail, verify the model is enabled in your AWS region
- If a topic is skipped, it was already used before
- If local terminal output looks garbled on Windows, set `PYTHONIOENCODING=utf-8`

## Git Safety

Before pushing:

- keep `.env` local only
- do not commit generated AWS temp JSON files
- do not commit local topic history

## License / Privacy

See [PRIVACY_POLICY.md](PRIVACY_POLICY.md) for the current privacy notes.
