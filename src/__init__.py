"""
AI Algorithm Daily Report System
Automatically generates and sends AI algorithm reports based on open-source large language models
"""

__version__ = "1.0.0"
__author__ = "AI Teacher"

from .algorithm_knowledge import (
    get_all_algorithms,
    get_algorithm_by_name,
    get_algorithms_by_category,
    get_all_categories,
    get_algorithm_names,
    get_today_algorithm
)
from .llm_client import LLMClient
from .report_generator import ReportGenerator
from .email_sender import EmailSender
from .scheduler import ReportScheduler

__all__ = [
    "get_all_algorithms",
    "get_algorithm_by_name",
    "get_algorithms_by_category",
    "get_all_categories",
    "get_algorithm_names",
    "get_today_algorithm",
    "LLMClient",
    "ReportGenerator",
    "EmailSender",
    "ReportScheduler"
]
