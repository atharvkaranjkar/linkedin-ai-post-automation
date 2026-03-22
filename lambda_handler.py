"""
AWS Lambda Handler for LinkedIn Post via Email
Generates posts and sends them via Email for manual LinkedIn posting.
Deployed to AWS Lambda and triggered by EventBridge for scheduled notifications.

Setup instructions:
1. Create a Lambda function with this code
2. Set up environment variables: EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER, AWS credentials
3. Create an EventBridge rule to trigger this at desired schedule
   - For weekdays at 10 AM UTC: cron(0 10 ? * MON-FRI *)
   - For daily at 9 AM UTC: cron(0 9 * * ? *)
4. Set this Lambda as the target for the EventBridge rule
5. Make sure lambda_handler.py is in the deployment package with all dependencies
"""

import json
import os
import sys
from datetime import datetime

# For local testing, add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from generate_topic import generate_topic
from generate_post import generate_post
from topic_db import topic_exists, save_topic
from email_sender import send_post_notification


def lambda_handler(event, context):
    """
    AWS Lambda handler for Email post notifications
    Triggered by EventBridge on a schedule
    Generates posts and sends them via Email for manual LinkedIn posting
    """
    print("="*60)
    print(f"📧 EMAIL NOTIFICATION - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    
    try:
        # Generate topic
        print("📝 Generating topic...")
        topic = generate_topic()
        print(f"✓ Topic: {topic}")
        
        # Check if topic was already used
        if topic_exists(topic):
            print("⚠️  Topic already used, skipping...")
            return {
                "statusCode": 200,
                "body": json.dumps({
                    "message": "Topic already used",
                    "topic": topic
                })
            }
        
        # Generate post
        print("✍️  Generating post content...")
        post = generate_post(topic)
        print(f"✓ Post generated ({len(post)} characters)")
        print(f"\n{post}\n")
        
        # Send via Email
        print("📧 Sending email notification...")
        email_success = send_post_notification(post)
        
        if not email_success:
            print("❌ Failed to send email")
            return {
                "statusCode": 500,
                "body": json.dumps({
                    "error": "Failed to send email",
                    "topic": topic
                })
            }
        
        # Save topic to database
        save_topic(topic)
        
        print("✓ Post sent via email! Check your inbox.")
        print("="*60)
        
        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Post sent via email successfully!",
                "topic": topic,
                "postLength": len(post),
                "timestamp": datetime.now().isoformat()
            })
        }
    
    except Exception as e:
        print(f"❌ Error during posting: {e}")
        import traceback
        traceback.print_exc()
        print("="*60)
        
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e),
                "message": "Failed to generate and send post"
            })
        }


# Local testing function
if __name__ == "__main__":
    # For local testing
    test_event = {
        "source": "aws.events",
        "detail-type": "Scheduled Event"
    }
    
    result = lambda_handler(test_event, None)
    print(f"\nLambda Response:\n{json.dumps(result, indent=2)}")
