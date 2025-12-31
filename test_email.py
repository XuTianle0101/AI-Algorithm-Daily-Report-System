#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Email sending test"""

import sys
sys.path.insert(0, '.')

from dotenv import load_dotenv
load_dotenv()

from src.email_sender import EmailSender
from config import EmailConfig


def test_email():
    """Test email sending"""
    print("=" * 60)
    print("📧 Email Sending Test")
    print("=" * 60)
    
    print("\nCurrent email configuration:")
    print(f"   SMTP Server: {EmailConfig.SMTP_SERVER}:{EmailConfig.SMTP_PORT}")
    print(f"   From: {EmailConfig.USERNAME}")
    print(f"   To: {EmailConfig.RECIPIENT}")
    
    sender = EmailSender()
    
    print("\nSending test email...")
    print("-" * 60)
    
    test_content = """
# Test Email

This is a test email to verify if the email sending functionality is working properly.

**Test Information:**
- Send time: Auto-generated
- Test status: In progress

If you receive this email, it means the email configuration is correct!

---
AI Algorithm Daily Report System
"""
    
    success = sender.send_report(
        algorithm_name="Test",
        report_content=test_content,
        recipient_email=EmailConfig.RECIPIENT,
        report_format="markdown"
    )
    
    print("-" * 60)
    
    if success:
        print("\n✅ Test email sent successfully!")
        print(f"📬 Please check inbox: {EmailConfig.RECIPIENT}")
    else:
        print("\n❌ Email sending failed")
        print("💡 Please check:")
        print("   1. SMTP server address and port are correct")
        print("   2. Username and password are correct")
        print("   3. For Gmail, need to use app-specific password")
        print("   4. Confirm recipient email address is correct")
    
    return success


if __name__ == "__main__":
    try:
        test_email()
    except KeyboardInterrupt:
        print("\n\n⚠️ User cancelled")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
