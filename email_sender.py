"""
Email Sender for LinkedIn Post Notifications
Sends generated posts via email using Gmail SMTP (free)
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from secrets_config import get_config_value

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv():
        return False

load_dotenv()


def send_email(subject, body):
    """
    Send email using Gmail SMTP (free)
    
    Args:
        subject: Email subject line
        body: Email body content
        
    Returns:
        True if successful, False otherwise
    """
    try:
        sender_email = get_config_value("EMAIL_SENDER")
        sender_password = get_config_value("EMAIL_PASSWORD")
        receiver_email = get_config_value("EMAIL_RECEIVER")
        
        if not all([sender_email, sender_password, receiver_email]):
            print("❌ Error: Missing email credentials in .env")
            print("   Required: EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER")
            return False
        
        # Create email message
        message = MIMEMultipart("alternative")
        message["Subject"] = subject
        message["From"] = sender_email
        message["To"] = receiver_email
        
        # Create HTML version with better formatting
        html = f"""\
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                    <h2 style="color: #0A66C2;">📝 LinkedIn Post</h2>
                    <hr style="border: none; border-top: 2px solid #0A66C2;">
                    <div style="background-color: #f5f5f5; padding: 15px; border-radius: 5px;">
                        <pre style="white-space: pre-wrap; word-wrap: break-word; font-family: Arial;">{body}</pre>
                    </div>
                    <hr style="border: none; border-top: 2px solid #0A66C2; margin-top: 20px;">
                    <p style="color: #666; font-size: 12px;">
                        ✅ Copy and paste this on LinkedIn manually<br>
                        This is an automated notification from your Post Generator
                    </p>
                </div>
            </body>
        </html>
        """
        
        # Attach both text and HTML versions
        text_part = MIMEText(body, "plain")
        html_part = MIMEText(html, "html")
        message.attach(text_part)
        message.attach(html_part)
        
        # Connect to Gmail SMTP server
        print("📧 Connecting to Gmail...")
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=10)
        server.login(sender_email, sender_password)
        
        # Send email
        print(f"📤 Sending email to {receiver_email}...")
        server.sendmail(sender_email, receiver_email, message.as_string())
        server.quit()
        
        return True
        
    except smtplib.SMTPAuthenticationError:
        print("❌ Error: Gmail authentication failed")
        print("   Solution: Use an App Password instead of regular password")
        print("   1. Go to https://myaccount.google.com/apppasswords")
        print("   2. Generate a new App Password for 'Mail'")
        print("   3. Use that password in EMAIL_PASSWORD")
        return False
    except smtplib.SMTPException as e:
        print(f"❌ SMTP Error: {e}")
        return False
    except Exception as e:
        print(f"❌ Error sending email: {e}")
        return False


def send_post_notification(post_content):
    """
    Send post notification via email
    
    Args:
        post_content: The generated LinkedIn post
        
    Returns:
        True if successful, False otherwise
    """
    subject = "✉️ New LinkedIn Post Ready"
    return send_email(subject, post_content)
