#!/usr/bin/env python3
"""Test report generation"""

import sys
sys.path.insert(0, '.')

from dotenv import load_dotenv
load_dotenv()

from src.report_generator import ReportGenerator
from src.algorithm_knowledge import get_algorithm_by_name

print("=" * 60)
print("Testing Convolutional Neural Network Report Generation")
print("=" * 60)

generator = ReportGenerator()

try:
    report = generator.generate_report("Convolutional Neural Network")
    
    print("\n" + "=" * 60)
    print("Report title:", report.get("title", ""))
    print("=" * 60)
    
    content = report.get("content", "")
    print("\nReport content (first 3000 characters):")
    print("-" * 60)
    print(content[:3000])
    print("\n...[content truncated]...")
    print("-" * 60)
    print(f"\nTotal length: {len(content)} characters")
    print("\n✅ Report generated successfully!")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
