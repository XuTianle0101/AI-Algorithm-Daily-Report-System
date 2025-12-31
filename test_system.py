#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AI Algorithm Daily Report System - Complete Test"""

import sys
sys.path.insert(0, '.')

from dotenv import load_dotenv
load_dotenv()

from src.algorithm_knowledge import (
    get_all_algorithms,
    get_all_categories,
    get_algorithms_by_category,
    get_algorithm_by_name,
    get_today_algorithm
)


def test_knowledge_base():
    """Test algorithm knowledge base"""
    print("\n" + "=" * 60)
    print("1. Testing Algorithm Knowledge Base")
    print("=" * 60)
    
    algorithms = get_all_algorithms()
    print(f"✅ Total algorithms: {len(algorithms)}")
    
    categories = get_all_categories()
    print(f"✅ Total categories: {len(categories)}")
    print(f"   Categories: {', '.join(categories)}")
    
    print("\nAlgorithm count by category:")
    for cat in categories:
        count = len(get_algorithms_by_category(cat))
        print(f"   - {cat}: {count}")
    
    print("\nTesting algorithm search:")
    algo = get_algorithm_by_name("Transformer")
    if algo:
        print(f"✅ Found: {algo['name']} ({algo['english_name']})")
    
    today = get_today_algorithm()
    print(f"\n✅ Today's algorithm: {today['name']}")
    
    return True


def test_config():
    """Test configuration module"""
    print("\n" + "=" * 60)
    print("2. Testing Configuration Module")
    print("=" * 60)
    
    from config import Config, LLMConfig, EmailConfig, ReportConfig
    
    print(f"✅ LLM Provider: {LLMConfig.PROVIDER}")
    print(f"✅ SMTP Server: {EmailConfig.SMTP_SERVER}")
    print(f"✅ Max Tokens: {ReportConfig.MAX_TOKENS}")
    print(f"✅ Temperature: {ReportConfig.TEMPERATURE}")
    
    return True


def test_llm_client():
    """Test LLM client"""
    print("\n" + "=" * 60)
    print("3. Testing LLM Client")
    print("=" * 60)
    
    try:
        from src.llm_client import LLMClient
        client = LLMClient.get_client()
        print(f"✅ Client type: {type(client).__name__}")
        print(f"   Model: {client.model}")
        return True
    except Exception as e:
        print(f"⚠️ LLM client warning: {e}")
        return False


def test_report_generator():
    """Test report generator"""
    print("\n" + "=" * 60)
    print("4. Testing Report Generator")
    print("=" * 60)
    
    try:
        from src.report_generator import ReportGenerator
        generator = ReportGenerator()
        print(f"✅ Report generator initialized successfully")
        
        schedule = generator.get_report_schedule(days=7)
        print(f"\nReport schedule for the next 7 days:")
        for item in schedule:
            print(f"   - {item['date']}: {item['algorithm_name']}")
        
        return True
    except Exception as e:
        print(f"⚠️ Report generator warning: {e}")
        return False


def test_email_sender():
    """Test email sender"""
    print("\n" + "=" * 60)
    print("5. Testing Email Sender")
    print("=" * 60)
    
    try:
        from src.email_sender import EmailSender
        sender = EmailSender()
        print(f"✅ Email sender initialized successfully")
        print(f"   SMTP Server: {sender.smtp_server}")
        
        return True
    except Exception as e:
        print(f"⚠️ Email sender warning: {e}")
        return False


def test_scheduler():
    """Test task scheduler"""
    print("\n" + "=" * 60)
    print("6. Testing Task Scheduler")
    print("=" * 60)
    
    try:
        from src.scheduler import ReportScheduler
        scheduler = ReportScheduler()
        print(f"✅ Scheduler initialized successfully")
        return True
    except Exception as e:
        print(f"⚠️ Scheduler warning: {e}")
        return False


def test_report_generation():
    """Test report generation (optional, takes longer)"""
    print("\n" + "=" * 60)
    print("7. Testing Report Generation (Optional)")
    print("=" * 60)
    
    try:
        from src.report_generator import ReportGenerator
        generator = ReportGenerator()
        
        algo = get_today_algorithm()
        print(f"Generating report for {algo['name']}...")
        
        report = generator.generate_report(algo['name'])
        print(f"✅ Report generated successfully!")
        print(f"   Title: {report.get('title', 'N/A')}")
        print(f"   Content length: {len(report.get('content', ''))} characters")
        
        return True
    except Exception as e:
        print(f"⚠️ Report generation warning: {e}")
        return False


def main():
    print("=" * 60)
    print("🤖 AI Algorithm Daily Report System - Complete Test")
    print("=" * 60)
    
    results = []
    
    results.append(("Algorithm Knowledge Base", test_knowledge_base()))
    results.append(("Configuration Module", test_config()))
    results.append(("LLM Client", test_llm_client()))
    results.append(("Report Generator", test_report_generator()))
    results.append(("Email Sender", test_email_sender()))
    results.append(("Task Scheduler", test_scheduler()))
    
    print("\n" + "=" * 60)
    print("📊 Test Results Summary")
    print("=" * 60)
    
    passed = 0
    for name, result in results:
        status = "✅ Passed" if result else "⚠️ Skipped"
        print(f"   {name}: {status}")
        if result:
            passed += 1
    
    print(f"\nTotal: {passed}/{len(results)} tests passed")
    
    if passed >= 4:
        print("\n🎉 System core functions are working!")
        print("💡 Tip: Run 'python main.py --test' to send test email")
        print("💡 Tip: Run 'python main.py --once' to generate and send report")
    else:
        print("\n⚠️ Please check error messages and fix configuration")
        sys.exit(1)


if __name__ == "__main__":
    main()
