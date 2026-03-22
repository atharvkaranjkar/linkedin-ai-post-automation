# AWS Deployment

This project is set up to run on AWS Lambda and trigger automatically on weekdays at 10:00 AM using EventBridge Scheduler.

## What gets created

- One Lambda function using `lambda_handler.lambda_handler`
- One DynamoDB table to store previously used topics
- One EventBridge Scheduler schedule for Monday-Friday at 10:00 AM
- One IAM role that lets the scheduler invoke the Lambda function

## Why DynamoDB is included

`topics.csv` works locally, but Lambda storage is ephemeral. In AWS, the app uses DynamoDB so used topics are not lost between runs.

## Before you deploy

1. Install the AWS CLI and AWS SAM CLI.
2. Configure AWS credentials with permission for Lambda, IAM, DynamoDB, CloudFormation, S3, Scheduler, and Bedrock.
3. Make sure the target AWS region has Amazon Bedrock enabled and access to `amazon.nova-lite-v1:0`.
4. Use a Gmail App Password for `EMAIL_PASSWORD`.

## Deploy with PowerShell

```powershell
.\deploy.ps1 `
  -StackName linkedin-post-stack `
  -Region us-east-1 `
  -EmailSender your_email@gmail.com `
  -EmailPassword your_gmail_app_password `
  -EmailReceiver your_email@gmail.com `
  -Timezone Asia/Kolkata
```

## Schedule details

- Cron expression: `cron(0 10 ? * MON-FRI *)`
- Timezone: `Asia/Kolkata` by default
- Result: the Lambda runs every Monday to Friday at 10:00 AM India time

If you want 10:00 AM in another timezone, change the `-Timezone` value during deployment.

## Local behavior

- Local runs still use `topics.csv`
- AWS Lambda runs use DynamoDB automatically through `TOPIC_STORE_BACKEND=dynamodb`
