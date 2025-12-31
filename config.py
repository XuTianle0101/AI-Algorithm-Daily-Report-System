"""
Configuration file
Manages all configuration items for the system
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """System configuration"""
    
    @classmethod
    def get(cls, key: str, default=None):
        """Get configuration value"""
        return os.getenv(key, default)
    
    @classmethod
    def get_int(cls, key: str, default: int = 0) -> int:
        """Get integer configuration value"""
        value = cls.get(key)
        if value is None:
            return default
        try:
            return int(value)
        except ValueError:
            return default
    
    @classmethod
    def get_bool(cls, key: str, default: bool = False) -> bool:
        """Get boolean configuration value"""
        value = cls.get(key)
        if value is None:
            return default
        return value.lower() in ('true', '1', 'yes')
    
    @classmethod
    def get_float(cls, key: str, default: float = 0.0) -> float:
        """Get float configuration value"""
        value = cls.get(key)
        if value is None:
            return default
        try:
            return float(value)
        except ValueError:
            return default


class LLMConfig:
    """LLM-related configuration"""
    
    PROVIDER = Config.get("LLM_PROVIDER", "openai")
    API_KEY = Config.get("OPENAI_API_KEY")
    BASE_URL = Config.get("OPENAI_BASE_URL")
    MODEL = Config.get("MODEL_NAME", "gpt-3.5-turbo")
    
    OLLAMA_BASE_URL = Config.get("OLLAMA_BASE_URL", "http://localhost:11434")
    LOCALAI_BASE_URL = Config.get("LOCALAI_BASE_URL", "http://localhost:8080")


class EmailConfig:
    """Email-related configuration"""
    
    SMTP_SERVER = Config.get("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT = Config.get_int("SMTP_PORT", 587)
    USERNAME = Config.get("EMAIL_USERNAME")
    PASSWORD = Config.get("EMAIL_PASSWORD")
    SENDER_NAME = Config.get("SENDER_NAME", "AI Teacher")
    
    # Support multiple recipients
    _RECIPIENT_RAW = Config.get("RECIPIENT_EMAIL")
    
    @classmethod
    def get_recipients(cls):
        """Get recipient list"""
        if not cls._RECIPIENT_RAW:
            return []
        
        return [r.strip() for r in cls._RECIPIENT_RAW.split(',') if r.strip()]
    
    @classmethod
    def get_recipient_string(cls):
        """Get recipient string (comma-separated)"""
        recipients = cls.get_recipients()
        return ", ".join(recipients)
    
    # Keep RECIPIENT as string for backward compatibility
    # Use get_recipients() method when list is needed
    RECIPIENT = Config.get("RECIPIENT_EMAIL")
    
    USE_TLS = Config.get_bool("SMTP_USE_TLS", True)


class SchedulerConfig:
    """Scheduler-related configuration"""
    
    SCHEDULE_TIME = Config.get("SCHEDULE_TIME", "16:00")
    TIMEZONE = Config.get("TIMEZONE", "Asia/Shanghai")


class ReportConfig:
    """Report-related configuration"""
    
    MAX_TOKENS = Config.get_int("MAX_TOKENS", 4000)
    TEMPERATURE = Config.get_float("TEMPERATURE", 0.7)
    REPORTS_DIR = Config.get("REPORTS_DIR", "reports")


class ConfigFloat:
    """Get float configuration value"""
    
    @classmethod
    def get_float(cls, key: str, default: float = 0.0) -> float:
        value = Config.get(key)
        if value is None:
            return default
        try:
            return float(value)
        except ValueError:
            return default


ReportConfig.TEMPERATURE = ConfigFloat.get_float("TEMPERATURE", 0.7)


def check_config() -> dict:
    """Check configuration completeness"""
    result = {
        "llm": {
            "provider": LLMConfig.PROVIDER,
            "api_key_configured": bool(LLMConfig.API_KEY),
            "model": LLMConfig.MODEL
        },
        "email": {
            "smtp_server": EmailConfig.SMTP_SERVER,
            "smtp_port": EmailConfig.SMTP_PORT,
            "username_configured": bool(EmailConfig.USERNAME),
            "password_configured": bool(EmailConfig.PASSWORD),
            "recipient_configured": bool(EmailConfig.RECIPIENT)
        },
        "scheduler": {
            "schedule_time": SchedulerConfig.SCHEDULE_TIME,
            "timezone": SchedulerConfig.TIMEZONE
        }
    }
    
    all_configured = (
        LLMConfig.API_KEY and
        EmailConfig.USERNAME and
        EmailConfig.PASSWORD and
        EmailConfig.RECIPIENT
    )
    
    result["all_configured"] = all_configured
    result["missing"] = []
    
    if not LLMConfig.API_KEY:
        result["missing"].append("OPENAI_API_KEY")
    if not EmailConfig.USERNAME:
        result["missing"].append("EMAIL_USERNAME")
    if not EmailConfig.PASSWORD:
        result["missing"].append("EMAIL_PASSWORD")
    if not EmailConfig.RECIPIENT:
        result["missing"].append("RECIPIENT_EMAIL")
    
    return result
