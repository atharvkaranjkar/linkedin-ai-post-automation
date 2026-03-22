"""
WhatsApp Post Notifier
Automatically generates content and sends notifications via WhatsApp.
"""

import schedule
import time
from datetime import datetime
from generate_topic import generate_topic
from generate_post import generate_post
from topic_db import topic_exists, save_topic
from whatsapp_sender import send_whatsapp_message


def post_daily():
    """Generate and send post via Email for manual LinkedIn posting"""
    print(f"\n{'='*60}")
    print(f"📧 EMAIL NOTIFICATION - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    
    try:
        # Generate topic
        print("📝 Generating topic...")
        topic = generate_topic()
        print(f"✓ Topic: {topic}")
        
        # Check if topic was already used
        if topic_exists(topic):
            print(f"⚠️  Topic already used, skipping...")
            return False
        
        # Generate post
        print("✍️  Generating post content...")
        post = generate_post(topic)
        print(f"✓ Post generated ({len(post)} characters)")
        print(f"\n{post}\n")
        
        # Send via Email
        print("📧 Sending email notification...")
        if send_post_notification(post):
            # Save topic to database
            save_topic(topic)
            print("✓ Post sent via email! Check your inbox.")
            return True
        else:
            print("❌ Failed to send email")
            return False
    
    except Exception as e:
        print(f"❌ Error during posting: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        print(f"{'='*60}\n")


def schedule_daily_post(hour=9, minute=0):
    """
    Schedule a daily post at a specific time
    
    Args:
        hour: Hour (0-23) in 24-hour format. Default: 9 (9 AM)
        minute: Minute (0-59). Default: 0
    """
    time_str = f"{hour:02d}:{minute:02d}"
    schedule.every().day.at(time_str).do(post_daily)
    print(f"✓ Scheduled daily post at {time_str}")


def schedule_weekday_post(hour=10, minute=0):
    """
    Schedule a post on weekdays (Monday to Friday) at a specific time
    
    Args:
        hour: Hour (0-23) in 24-hour format. Default: 10 (10 AM)
        minute: Minute (0-59). Default: 0
    """
    time_str = f"{hour:02d}:{minute:02d}"
    weekdays = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday']
    
    for day in weekdays:
        getattr(schedule.every(), day).at(time_str).do(post_daily)
        print(f"✓ Scheduled {day.capitalize()} at {time_str}")


def schedule_multiple_posts(times):
    """
    Schedule multiple posts per day
    
    Args:
        times: List of times as "HH:MM" strings
        Example: schedule_multiple_posts(["09:00", "14:00", "18:00"])
    """
    for time_str in times:
        hour, minute = map(int, time_str.split(":"))
        schedule.every().day.at(time_str).do(post_daily)
        print(f"✓ Scheduled post at {time_str}")


def run_scheduler():
    """Run the scheduler (blocking call)"""
    print(f"\n{'='*60}")
    print("📅 EMAIL AUTO NOTIFIER")
    print(f"{'='*60}")
    print(f"Started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Press Ctrl+C to stop\n")
    
    while True:
        try:
            schedule.run_pending()
            time.sleep(60)
        except KeyboardInterrupt:
            print("\n\n⚠️  Scheduler stopped by user")
            break
        except Exception as e:
            print(f"❌ Scheduler error: {e}")
            time.sleep(60)


def get_next_run_time():
    """Get the next scheduled post time"""
    if schedule.jobs:
        next_job = schedule.next_run()
        return next_job
    return None


if __name__ == "__main__":
    # Example: Schedule daily post at 9:00 AM
    schedule_daily_post(hour=9, minute=0)
    
    # Run the scheduler
    run_scheduler()
