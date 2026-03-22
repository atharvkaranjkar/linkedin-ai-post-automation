"""
LinkedIn Auto Post - Email Notification
Generates LinkedIn posts and sends them via Email for manual posting.
You receive the post in your email and can copy-paste it on LinkedIn yourself.

Usage:
    python main.py                    # Generate and send once
    python main.py --schedule         # Start scheduler for daily notifications
    python main.py --schedule --weekdays  # Schedule for M-F at 10 AM (RECOMMENDED)
    python main.py --schedule --time 14:30  # Schedule at specific time daily
"""

import sys
import argparse
from generate_topic import generate_topic
from generate_post import generate_post
from topic_db import topic_exists, save_topic
from email_sender import send_post_notification


def post_once():
    """Generate and post once immediately"""
    print("\n" + "="*60)
    print("📤 ONE-TIME POST")
    print("="*60 + "\n")

    try:
        print("📝 Generating topic...")
        topic = generate_topic()
        print(f"✓ Topic: {topic}\n")

        if topic_exists(topic):
            print("⚠️  Topic already used")
            return False

        print("✍️  Generating post content...")
        post = generate_post(topic)
        print(f"✓ Post generated ({len(post)} characters)\n")

        print("Post preview:")
        print(f"{post}\n")

        print("� Sending email...")
        if send_post_notification(post):
            save_topic(topic)
            print("✓ Post sent via email!")
            print("📋 Check your inbox to copy and paste on LinkedIn.\n")
            return True
        else:
            print("❌ Failed to send email")
            return False
    
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def start_scheduler(times=None, weekdays=False):
    """Start the scheduler"""
    from scheduler import schedule_daily_post, schedule_weekday_post, schedule_multiple_posts, run_scheduler
    
    if times:
        # Multiple times
        schedule_multiple_posts(times)
    elif weekdays:
        # Weekdays only at 10 AM
        schedule_weekday_post(hour=10, minute=0)
    else:
        # Default: 9 AM daily
        schedule_daily_post(hour=9, minute=0)
    
    # Run scheduler (blocking)
    run_scheduler()


def main():
    parser = argparse.ArgumentParser(
        description="LinkedIn Auto Post - Automatic content generation and posting",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                       # Post once now
  python main.py --schedule            # Start scheduler (9 AM daily)
  python main.py --schedule --weekdays # Schedule M-F at 10 AM
  python main.py --schedule --time 14:30  # Schedule at specific time
  python main.py --schedule --times 09:00 14:00 18:00  # Multiple times daily
        """
    )
    
    parser.add_argument(
        "--schedule",
        action="store_true",
        help="Run in scheduler mode (continuous posting at intervals)"
    )
    
    parser.add_argument(
        "--weekdays",
        action="store_true",
        help="Schedule posts on weekdays only (M-F) at 10 AM (use with --schedule)"
    )
    
    parser.add_argument(
        "--time",
        type=str,
        help="Time to post in HH:MM format (24-hour, e.g., 14:30 for 2:30 PM)"
    )
    
    parser.add_argument(
        "--times",
        nargs="+",
        help="Multiple times to post daily (e.g., 09:00 14:00 18:00)"
    )
    
    args = parser.parse_args()
    
    # Validate time arguments
    if args.time and args.times:
        print("❌ Error: Cannot use both --time and --times together")
        sys.exit(1)
    
    if args.time and args.weekdays:
        print("❌ Error: Cannot use --time with --weekdays")
        sys.exit(1)
    
    if args.times and args.weekdays:
        print("❌ Error: Cannot use --times with --weekdays")
        sys.exit(1)
    
    if args.schedule:
        # Scheduler mode
        if args.weekdays:
            start_scheduler(weekdays=True)
        else:
            times = args.times or ([args.time] if args.time else None)
            start_scheduler(times)
    else:
        # One-time post
        if args.time or args.times or args.weekdays:
            print("⚠️  Note: --time, --times, and --weekdays only work with --schedule flag")
        
        success = post_once()
        sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()