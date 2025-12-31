#!/usr/bin/env python3
"""
AI Algorithm Daily Report System - Main program entry

Based on open-source large language models, automatically generates and sends daily AI algorithm reports.

Usage:
    python main.py [OPTIONS]

Examples:
    python main.py                    # Start scheduled task
    python main.py --once             # Run once and exit
    python main.py --test             # Send test email
    python main.py --algorithm CNN    # Generate report for specified algorithm
    python main.py --list             # List all algorithms
    python main.py --schedule         # View report schedule for next week
"""

import sys
import argparse
import logging
from datetime import datetime

from dotenv import load_dotenv
load_dotenv()

from src.algorithm_knowledge import (
    get_all_algorithms,
    get_algorithm_by_name,
    get_all_categories
)
from src.llm_client import LLMClient
from src.report_generator import ReportGenerator
from src.email_sender import EmailSender
from src.scheduler import ReportScheduler
from config import check_config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def print_banner():
    """Print program banner"""
    banner = """
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║      🤖 AI Algorithm Daily Report System v1.0.0            ║
║                                                            ║
║      AI algorithm education platform based on              ║
║      open-source large language models                     ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
"""
    print(banner)


def cmd_list(args):
    """List all algorithms"""
    algorithms = get_all_algorithms()
    
    print("\n📚 Supported AI Algorithms")
    print("=" * 80)
    
    categories = {}
    for algo in algorithms:
        cat = algo["category"]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(algo)
    
    for cat, algos in categories.items():
        print(f"\n🔹 {cat} ({len(algos)})")
        print("-" * 60)
        for algo in algos:
            difficulty_emoji = {
                "beginner": "🟢",
                "intermediate": "🟡",
                "advanced": "🔴"
            }
            emoji = difficulty_emoji.get(algo["difficulty"], "⚪")
            print(f"  {emoji} {algo['name']} ({algo['english_name']})")
            print(f"      Year: {algo.get('year', 'Unknown')} | Difficulty: {algo['difficulty']}")
    
    print("\n" + "=" * 80)
    print(f"Total: {len(algorithms)} algorithms")
    print()


def cmd_schedule(args):
    """View report schedule"""
    generator = ReportGenerator()
    schedule = generator.get_report_schedule(days=args.days)
    
    print(f"\n📅 Report schedule for the next {args.days} days")
    print("=" * 80)
    
    for item in schedule:
        print(f"📆 {item['date']}: {item['algorithm_name']} ({item['english_name']})")
        print(f"   Category: {item['category']}")
        print()
    
    print("=" * 80)


def cmd_check_config(args):
    """Check configuration"""
    print("\n🔍 Configuration Check")
    print("=" * 80)
    
    config_status = check_config()
    
    print("\n📡 LLM Configuration:")
    print(f"   Provider: {config_status['llm']['provider']}")
    print(f"   Model: {config_status['llm']['model']}")
    print(f"   API Key: {'✓ Configured' if config_status['llm']['api_key_configured'] else '✗ Not configured'}")
    
    print("\n📧 Email Configuration:")
    print(f"   SMTP Server: {config_status['email']['smtp_server']}:{config_status['email']['smtp_port']}")
    print(f"   Username: {'✓ Configured' if config_status['email']['username_configured'] else '✗ Not configured'}")
    print(f"   Password: {'✓ Configured' if config_status['email']['password_configured'] else '✗ Not configured'}")
    print(f"   Recipients: {'✓ Configured' if config_status['email']['recipient_configured'] else '✗ Not configured'}")
    
    print("\n⏰ Scheduler Configuration:")
    print(f"   Schedule Time: {config_status['scheduler']['schedule_time']}")


def cmd_algorithm(args):
    """Generate report for specified algorithm"""
    generator = ReportGenerator()
    report = generator.generate_report(args.algorithm)
    print(f"\n📊 {args.algorithm} Algorithm Report")
    print("=" * 80)
    print(report.get("title", ""))
    print("-" * 80)
    print(report.get("content", "")[:2000])
    print("\nReport generated successfully")


def cmd_test_email(args):
    """Send test email"""
    sender = EmailSender()
    generator = ReportGenerator()
    
    today_algo = get_all_algorithms()[0]
    report = generator.generate_report(today_algo["name"])
    
    success = sender.send_report(today_algo["name"], report.get("content", ""))
    if success:
        print("\n✅ Test email sent successfully!")
    else:
        print("\n❌ Email sending failed, please check configuration")


def cmd_run_once(args):
    """Run report generation and sending once"""
    generator = ReportGenerator()
    sender = EmailSender()
    
    today_algo = get_all_algorithms()[1]
    print(f"\n📊 Generating report for {today_algo['name']}...")
    
    report = generator.generate_report(today_algo["name"])
    
    print("\n📧 Sending email...")
    success = sender.send_report(today_algo["name"], report.get("content", ""))
    
    if success:
        print("\n✅ Report generated and sent successfully!")
    else:
        print("\n❌ Email sending failed, please check SMTP configuration")


def cmd_stop_daemon(args):
    """Stop background scheduler"""
    from src.scheduler import DaemonScheduler
    
    success = DaemonScheduler.stop_daemon()
    if success:
        print("\n✅ Background scheduler stopped")
    else:
        print("\n⚠️ No running background scheduler found")


def cmd_status_daemon(args):
    """View background scheduler status"""
    from src.scheduler import DaemonScheduler
    
    status = DaemonScheduler.get_daemon_status()
    
    if status["running"]:
        print("\n🔄 Background scheduler is running")
        print(f"   PID: {status['pid']}")
        print(f"   Start time: {status['start_time']}")
        print(f"   Next run: {status['next_run']}")
    else:
        print("\n⏸️ Background scheduler is not running")


def cmd_run_daemon(args):
    """Run scheduler in background"""
    from src.scheduler import DaemonScheduler
    
    try:
        scheduler = DaemonScheduler()
        scheduler.start_daemon()
    except Exception as e:
        print(f"\n❌ Background scheduler startup failed: {e}")
        return
    
    print("\n🚀 Background scheduler started successfully")
    print("💡 Tip: Use 'python main.py --status' to check status")
    print("💡 Tip: Use 'python main.py --stop' to stop scheduler")


def main():
    """Main function"""
    print_banner()
    
    parser = argparse.ArgumentParser(
        description="AI Algorithm Daily Report System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Start scheduled task
  python main.py --once             # Run once and exit
  python main.py --test             # Send test email
  python main.py --algorithm CNN    # Generate report for specified algorithm
  python main.py --list             # List all algorithms
  python main.py --schedule         # View report schedule for next week
  python main.py --check            # Check configuration status
        """
    )
    
    parser.add_argument("--list", action="store_true", help="List all algorithms")
    parser.add_argument("--schedule", action="store_true", help="View report schedule")
    parser.add_argument("--check", action="store_true", help="Check configuration status")
    parser.add_argument("--once", action="store_true", help="Run report generation and sending once")
    parser.add_argument("--test", action="store_true", help="Send test email")
    parser.add_argument("--algorithm", type=str, metavar="NAME", help="Generate report for specified algorithm")
    parser.add_argument("--days", type=int, default=7, metavar="N", help="Days to display schedule (default: 7)")
    
    # Background scheduler related arguments
    parser.add_argument("--daemon", action="store_true", help="Run scheduler in background")
    parser.add_argument("--stop", action="store_true", help="Stop background scheduler")
    parser.add_argument("--status", action="store_true", help="View background scheduler status")
    
    args = parser.parse_args()
    
    if args.list:
        cmd_list(args)
    elif args.schedule:
        cmd_schedule(args)
    elif args.check:
        cmd_check_config(args)
    elif args.algorithm:
        cmd_algorithm(args)
    elif args.test:
        cmd_test_email(args)
    elif args.once:
        cmd_run_once(args)
    elif args.daemon:
        cmd_run_daemon(args)
    elif args.stop:
        cmd_stop_daemon(args)
    elif args.status:
        cmd_status_daemon(args)
    else:
        print("\n🚀 Starting scheduled task mode...")
        print("   Use --help to see available commands")
        print()
        
        scheduler = ReportScheduler()
        
        generator = ReportGenerator()
        sender = EmailSender()
        
        scheduler.set_components(generator, sender)
        scheduler.start()
        
        try:
            while True:
                import time
                time.sleep(60)
        except KeyboardInterrupt:
            print("\n\n👋 Stopping scheduler...")
            scheduler.stop()
            print("Program exited")


if __name__ == "__main__":
    main()
