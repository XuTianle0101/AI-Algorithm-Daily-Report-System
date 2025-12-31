"""
Email sending module
Supports SMTP protocol for sending algorithm report emails
"""

import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from typing import Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmailSender:
    """Email sender"""
    
    def __init__(
        self,
        smtp_server: str = None,
        smtp_port: int = None,
        username: str = None,
        password: str = None,
        use_tls: bool = True
    ):
        self.smtp_server = smtp_server or os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = smtp_port or int(os.getenv("SMTP_PORT", 587))
        self.username = username or os.getenv("EMAIL_USERNAME")
        self.password = password or os.getenv("EMAIL_PASSWORD")
        self.use_tls = use_tls
        self.sender_name = os.getenv("SENDER_NAME", "AI Teacher")
    
    def send_report(
        self,
        algorithm_name: str,
        report_content: str,
        recipient_email: str = None,
        report_format: str = "markdown",
        attachments: list = None
    ) -> bool:
        """Send algorithm report email"""
        recipients = recipient_email or os.getenv("RECIPIENT_EMAIL")
        
        if not recipients:
            raise ValueError("Recipient email not configured, please set RECIPIENT_EMAIL environment variable")
        
        # Parse multiple recipients
        if isinstance(recipients, str):
            recipient_list = [r.strip() for r in recipients.split(',')]
        else:
            recipient_list = [recipients]
        
        if not recipient_list:
            raise ValueError("No valid recipient email addresses configured")
        
        try:
            msg = MIMEMultipart("alternative")
            
            msg["Subject"] = f"📚 AI Algorithm Daily Report - {algorithm_name}"
            msg["From"] = f"{self.sender_name} <{self.username}>"
            msg["To"] = ", ".join(recipient_list)
            
            if report_format == "markdown":
                html_content = self._convert_markdown_to_html(report_content)
                part = MIMEText(html_content, "html", "utf-8")
            else:
                part = MIMEText(report_content, "plain", "utf-8")
            
            msg.attach(part)
            
            if attachments:
                for attachment_path in attachments:
                    self._attach_file(msg, attachment_path)
            
            if self.smtp_port == 465:
                server = smtplib.SMTP_SSL(self.smtp_server, self.smtp_port)
            else:
                server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            
            if self.use_tls and self.smtp_port != 465:
                server.starttls()
            
            server.login(self.username, self.password)
            server.send_message(msg)
            server.quit()
            
            logger.info(f"Report sent successfully to: {', '.join(recipient_list)}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to send email: {str(e)}")
            raise
    
    def send_daily_report(
        self,
        report: dict,
        recipient_email: str = None
    ) -> bool:
        """Send daily report"""
        from src.report_generator import ReportGenerator
        
        generator = ReportGenerator()
        html_content = generator._format_as_markdown(report)
        
        return self.send_report(
            algorithm_name=report["algorithm_name"],
            report_content=html_content,
            recipient_email=recipient_email,
            report_format="markdown"
        )
    
    def send_test_email(self, recipient_email: str = None) -> bool:
        """Send test email"""
        test_content = """
# Test Email

This is a test email to verify that the email configuration is correct.

If you receive this email, it means:
- SMTP server configuration is correct
- Email authentication is successful
- Email sending functionality is working properly

Thank you for using the AI Teacher Daily Algorithm Report system!
        """
        
        return self.send_report(
            algorithm_name="System Test",
            report_content=test_content,
            recipient_email=recipient_email or os.getenv("RECIPIENT_EMAIL"),
            report_format="markdown"
        )
    
    def _convert_markdown_to_html(self, markdown_text: str) -> str:
        """Convert Markdown to HTML"""
        import re
        
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {{
            font-family: 'Microsoft YaHei', 'Segoe UI', Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            line-height: 1.8;
            color: #333;
            background-color: #f5f5f5;
        }}
        .container {{
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 15px;
            margin-bottom: 25px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
            border-left: 4px solid #3498db;
            padding-left: 10px;
        }}
        h3 {{
            color: #7f8c8d;
            margin-top: 20px;
        }}
        p {{
            margin: 15px 0;
        }}
        ul, ol {{
            margin: 15px 0;
            padding-left: 30px;
        }}
        li {{
            margin: 8px 0;
        }}
        code {{
            background-color: #f4f4f4;
            padding: 2px 8px;
            border-radius: 4px;
            font-family: 'Consolas', 'Monaco', monospace;
            font-size: 0.9em;
        }}
        pre {{
            background-color: #282c34;
            color: #abb2bf;
            padding: 15px;
            border-radius: 8px;
            overflow-x: auto;
            font-family: 'Consolas', 'Monaco', monospace;
            font-size: 0.85em;
        }}
        blockquote {{
            border-left: 4px solid #3498db;
            margin: 20px 0;
            padding: 10px 20px;
            background-color: #f8f9fa;
            color: #555;
        }}
        hr {{
            border: none;
            border-top: 2px solid #ecf0f1;
            margin: 30px 0;
        }}
        .footer {{
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 2px solid #ecf0f1;
            color: #95a5a6;
            font-size: 0.9em;
        }}
        .badge {{
            display: inline-block;
            padding: 3px 10px;
            border-radius: 15px;
            font-size: 0.8em;
            font-weight: bold;
        }}
        .badge-category {{
            background-color: #3498db;
            color: white;
        }}
        .badge-difficulty {{
            background-color: #27ae60;
            color: white;
        }}
    </style>
</head>
<body>
    <div class="container">
        {self._markdown_to_html(markdown_text)}
        <div class="footer">
            <p>🤖 Auto-generated by the AI Teacher Daily Algorithm Report System</p>
            <p>📧 For questions, please contact the administrator</p>
        </div>
    </div>
</body>
</html>
        """
        return html
    
    def _markdown_to_html(self, text: str) -> str:
        """Simple Markdown to HTML conversion"""
        import re
        
        lines = text.split('\n')
        html_lines = []
        in_code_block = False
        code_content = []
        
        for line in lines:
            if line.startswith('```'):
                if not in_code_block:
                    in_code_block = True
                    code_content = []
                else:
                    in_code_block = False
                    code_html = '<pre><code>' + '\n'.join(code_content) + '</code></pre>'
                    html_lines.append(code_html)
                continue
            
            if in_code_block:
                code_content.append(line)
                continue
            
            original_line = line
            
            line = re.sub(r'^# (.+)$', r'<h1>\1</h1>', line)
            line = re.sub(r'^## (.+)$', r'<h2>\1</h2>', line)
            line = re.sub(r'^### (.+)$', r'<h3>\1</h3>', line)
            line = re.sub(r'^#### (.+)$', r'<h4>\1</h4>', line)
            
            line = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', line)
            line = re.sub(r'`(.+?)`', r'<code>\1</code>', line)
            line = re.sub(r'~~(.+?)~~', r'<del>\1</del>', line)
            
            line = re.sub(r'^\* (.+)$', r'<li>\1</li>', line)
            line = re.sub(r'^- (.+)$', r'<li>\1</li>', line)
            line = re.sub(r'^\d+\. (.+)$', r'<li>\1</li>', line)
            
            line = re.sub(r'^\> (.+)$', r'<blockquote>\1</blockquote>', line)
            
            line = re.sub(r'\[([^\]]+)\]\(([^\)]+)\)', r'<a href="\2">\1</a>', line)
            
            if original_line == line and line.strip():
                if not line.startswith('<') and not line.startswith('<li>'):
                    line = f'<p>{line}</p>'
            
            if line.strip():
                html_lines.append(line)
        
        html = '\n'.join(html_lines)
        
        html = re.sub(r'<p>(<h[1-6]>.*</h[1-6]>)?</p>', r'\1', html)
        html = re.sub(r'<p>(<blockquote>.*</blockquote>)</p>', r'\1', html)
        
        return html
    
    def _attach_file(self, msg: MIMEMultipart, file_path: str):
        """Add attachment"""
        try:
            with open(file_path, 'rb') as f:
                part = MIMEApplication(f.read())
                part.add_header('Content-Disposition', 'attachment', filename=os.path.basename(file_path))
                msg.attach(part)
        except Exception as e:
            logger.warning(f"Unable to add attachment {file_path}: {str(e)}")
    
    def verify_config(self) -> dict:
        """Verify email configuration"""
        result = {
            "smtp_server": bool(self.smtp_server),
            "smtp_port": bool(self.smtp_port),
            "username": bool(self.username),
            "password": bool(self.password),
            "recipient": bool(os.getenv("RECIPIENT_EMAIL"))
        }
        
        result["all_configured"] = all(result.values())
        return result
