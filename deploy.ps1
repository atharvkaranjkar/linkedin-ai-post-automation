$ErrorActionPreference = "Stop"

param(
    [string]$StackName = "linkedin-post-stack",
    [string]$Region = "us-east-1",
    [string]$EmailSender,
    [string]$EmailPassword,
    [string]$EmailReceiver,
    [string]$Timezone = "Asia/Kolkata",
    [string]$TopicTableName = "linkedin-post-topics"
)

if (-not $EmailSender -or -not $EmailPassword -or -not $EmailReceiver) {
    throw "Provide -EmailSender, -EmailPassword, and -EmailReceiver."
}

sam build

sam deploy `
  --stack-name $StackName `
  --region $Region `
  --capabilities CAPABILITY_IAM `
  --resolve-s3 `
  --parameter-overrides `
    AwsRegion=$Region `
    EmailSender=$EmailSender `
    EmailPassword=$EmailPassword `
    EmailReceiver=$EmailReceiver `
    ScheduleTimezone=$Timezone `
    TopicTableName=$TopicTableName
