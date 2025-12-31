"""
Scheduled task module
Uses APScheduler to implement daily scheduled tasks
"""

import os
import logging
from datetime import datetime, timedelta
from typing import Callable, Optional
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.events import EVENT_JOB_EXECUTED, EVENT_JOB_ERROR, EVENT_JOB_MISSED

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ReportScheduler:
    """Report scheduler"""
    
    def __init__(self, schedule_time: str = None, timezone: str = "Asia/Shanghai"):
        # Read default schedule time from configuration
        if schedule_time is None:
            from config import SchedulerConfig
            schedule_time = SchedulerConfig.SCHEDULE_TIME
        
        self.schedule_time = schedule_time
        self.timezone = timezone
        self.scheduler = BlockingScheduler(timezone=timezone)
        self.report_generator = None
        self.email_sender = None
    
    def set_components(self, report_generator, email_sender):
        """Set report generator and email sender"""
        self.report_generator = report_generator
        self.email_sender = email_sender
    
    def start(self):
        """Start the scheduler"""
        if not self.report_generator or not self.email_sender:
            logger.error("Please set report_generator and email_sender first")
            return
        
        hour, minute = self.schedule_time.split(':')
        
        self.scheduler.add_job(
            self._daily_report_job,
            CronTrigger(hour=int(hour), minute=int(minute)),
            id='daily_report',
            name='Daily AI Algorithm Report',
            replace_existing=True,
            misfire_grace_time=3600
        )
        
        self.scheduler.add_listener(
            self._job_listener,
            EVENT_JOB_EXECUTED | EVENT_JOB_ERROR | EVENT_JOB_MISSED
        )
        
        logger.info(f"Scheduler started, will generate and send reports daily at {self.schedule_time}")
        
        try:
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            logger.info("Scheduler stopped")
            self.scheduler.shutdown()
    
    def _daily_report_job(self):
        """Daily report task"""
        logger.info("Starting daily report task...")
        
        try:
            report = self.report_generator.get_daily_report()
            logger.info(f"Report generated: {report['algorithm_name']}")
            
            self.email_sender.send_daily_report(report)
            logger.info(f"Report sent to email")
            
            self._save_report_to_file(report)
            
            logger.info("Daily report task completed")
            
        except Exception as e:
            logger.error(f"Daily report task failed: {str(e)}")
            raise
    
    def _job_listener(self, event):
        """Job event listener"""
        if event.exception:
            logger.error(f"Job execution error: {event.exception}")
        else:
            logger.info(f"Job execution successful: {event.job_id}")
    
    def _save_report_to_file(self, report):
        """Save report to file"""
        reports_dir = "reports"
        if not os.path.exists(reports_dir):
            os.makedirs(reports_dir)
        
        from src.report_generator import ReportGenerator
        
        generator = ReportGenerator()
        md_content = generator._format_as_markdown(report)
        
        date_str = datetime.now().strftime("%Y-%m-%d")
        file_name = f"{reports_dir}/{date_str}_{report['algorithm_name']}.md"
        
        with open(file_name, 'w', encoding='utf-8') as f:
            f.write(md_content)
        
        logger.info(f"Report saved to: {file_name}")
    
    def run_now(self):
        """Run report task immediately (for testing)"""
        logger.info("Executing report task immediately...")
        
        try:
            report = self.report_generator.get_daily_report()
            logger.info(f"Report generated: {report['algorithm_name']}")
            
            self.email_sender.send_daily_report(report)
            logger.info(f"Report sent to email")
            
            self._save_report_to_file(report)
            
            logger.info("Report task completed")
            return report
            
        except Exception as e:
            logger.error(f"Report task execution failed: {str(e)}")
            raise
    
    def run_algorithm(self, algorithm_name: str):
        """Generate and send report for specified algorithm"""
        logger.info(f"Generating report for algorithm: {algorithm_name}")
        
        try:
            report = self.report_generator.generate_report(algorithm_name)
            logger.info(f"Report generated: {report['algorithm_name']}")
            
            self.email_sender.send_daily_report(report)
            logger.info(f"Report sent to email")
            
            self._save_report_to_file(report)
            
            logger.info("Report task completed")
            return report
            
        except Exception as e:
            logger.error(f"Report task execution failed: {str(e)}")
            raise
    
    def get_next_run_time(self):
        """Get next run time"""
        job = self.scheduler.get_job('daily_report')
        if job:
            return job.next_run_time
        return None
    
    def get_job_info(self):
        """Get scheduled task information"""
        job = self.scheduler.get_job('daily_report')
        if job:
            return {
                "id": job.id,
                "name": job.name,
                "next_run_time": str(job.next_run_time),
                "trigger": str(job.trigger)
            }
        return None
    
    def stop(self):
        """Stop the scheduler"""
        logger.info("Stopping scheduler...")
        self.scheduler.shutdown(wait=False)
        logger.info("Scheduler stopped")


def create_scheduler(schedule_time: str = None) -> ReportScheduler:
    """Create scheduler instance"""
    return ReportScheduler(schedule_time=schedule_time)


class DaemonScheduler(ReportScheduler):
    """Background scheduler supporting detached operation"""
    
    PID_FILE = "ai_scheduler.pid"
    LOG_FILE = "logs/daemon.log"
    
    @classmethod
    def start_daemon(cls):
        """Start the background scheduler"""
        if cls._is_running():
            raise RuntimeError("Background scheduler is already running")
        
        pid = os.getpid()
        
        # Save PID file
        with open(cls.PID_FILE, 'w') as f:
            f.write(str(pid))
        
        # Create logs directory
        os.makedirs("logs", exist_ok=True)
        
        # Reconfigure logging to file
        import logging.handlers
        file_handler = logging.handlers.RotatingFileHandler(
            cls.LOG_FILE, 
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5
        )
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        ))
        
        # Remove console handlers, keep only file handler
        root_logger = logging.getLogger()
        for handler in root_logger.handlers[:]:
            if isinstance(handler, logging.StreamHandler):
                root_logger.removeHandler(handler)
        
        root_logger.addHandler(file_handler)
        root_logger.setLevel(logging.INFO)
        
        # Create scheduler and set components
        scheduler = cls()
        
        # Set report generator and email sender
        from src.report_generator import ReportGenerator
        from src.email_sender import EmailSender
        
        report_generator = ReportGenerator()
        email_sender = EmailSender()
        scheduler.set_components(report_generator, email_sender)
        
        # Start scheduler and keep running
        try:
            logger.info("Starting background scheduler...")
            scheduler.start()  # This will block the current thread
        except (KeyboardInterrupt, SystemExit):
            logger.info("Background scheduler interrupted")
        except Exception as e:
            logger.error(f"Background scheduler error: {e}")
        finally:
            logger.info("Background scheduler stopped")
            # Clean up PID file
            if os.path.exists(cls.PID_FILE):
                os.remove(cls.PID_FILE)
    
    @classmethod
    def stop_daemon(cls) -> bool:
        """Stop the background scheduler"""
        if not cls._is_running():
            return False
        
        # Read PID and terminate process
        with open(cls.PID_FILE, 'r') as f:
            pid = int(f.read().strip())
        
        try:
            import psutil
            # Use psutil to terminate process
            process = psutil.Process(pid)
            process.terminate()
            process.wait(timeout=5)
        except ImportError:
            # If psutil is not available, use command line methods
            import subprocess
            import platform
            
            if platform.system() == "Windows":
                # Windows: use taskkill command
                try:
                    subprocess.run(['taskkill', '/PID', str(pid), '/F'], check=True, timeout=5)
                except (subprocess.TimeoutExpired, subprocess.SubprocessError):
                    pass
            else:
                # Linux/Unix: use kill command
                try:
                    os.kill(pid, 15)  # Send SIGTERM
                except (OSError, ProcessLookupError):
                    pass
        
        # Delete PID file
        if os.path.exists(cls.PID_FILE):
            os.remove(cls.PID_FILE)
        
        return True
    
    @classmethod
    def get_daemon_status(cls) -> dict:
        """Get background scheduler status"""
        if not cls._is_running():
            return {
                "running": False,
                "pid": None,
                "start_time": None,
                "next_run": None
            }
        
        with open(cls.PID_FILE, 'r') as f:
            pid = int(f.read().strip())
        
        return {
            "running": True,
            "pid": pid,
            "start_time": datetime.fromtimestamp(os.path.getctime(cls.PID_FILE)).strftime("%Y-%m-%d %H:%M:%S"),
            "next_run": f"Daily at {cls._get_schedule_time()}"  # Read from configuration
        }
    
    @classmethod
    def _get_schedule_time(cls) -> str:
        """Get schedule time from configuration"""
        from config import SchedulerConfig
        return SchedulerConfig.SCHEDULE_TIME
    
    @classmethod
    def _is_running(cls) -> bool:
        """Check if background scheduler is running"""
        if not os.path.exists(cls.PID_FILE):
            return False
        
        try:
            with open(cls.PID_FILE, 'r') as f:
                pid = int(f.read().strip())
            
            # Cross-platform check if process exists
            try:
                import psutil
                return psutil.pid_exists(pid)
            except ImportError:
                # If psutil is not available, use simplified check
                import subprocess
                import platform
                
                if platform.system() == "Windows":
                    # Windows: use tasklist command to check process
                    try:
                        result = subprocess.run(
                            ['tasklist', '/FI', f'PID eq {pid}'], 
                            capture_output=True, 
                            text=True, 
                            timeout=5
                        )
                        return str(pid) in result.stdout
                    except (subprocess.TimeoutExpired, subprocess.SubprocessError):
                        return False
                else:
                    # Linux/Unix: use kill command
                    try:
                        os.kill(pid, 0)
                        return True
                    except (OSError, ProcessLookupError):
                        return False
                        
        except (ValueError, FileNotFoundError):
            # PID file is corrupted or cannot be read, clean up file
            if os.path.exists(cls.PID_FILE):
                os.remove(cls.PID_FILE)
            return False
