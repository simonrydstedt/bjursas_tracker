"""Email notification module for Björsäs tracker."""

import logging
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path
from typing import Dict, Set

logger = logging.getLogger(__name__)

# Type alias: date string -> set of accommodation names
DailyAvailability = Dict[str, Set[str]]


class EmailNotifier:
    """Handle email notifications for new availability."""

    def __init__(
        self,
        smtp_server: str = "smtp.gmail.com",
        smtp_port: int = 587,
        sender_email: str = None,
        sender_password: str = None,
    ):
        """
        Initialize email notifier.
        
        Args:
            smtp_server: SMTP server address
            smtp_port: SMTP server port
            sender_email: Email to send from (set via .env or param)
            sender_password: Email password/app password (set via .env or param)
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sender_email = sender_email
        self.sender_password = sender_password
        
        # Load from .env if not provided
        if not self.sender_email or not self.sender_password:
            self._load_env_credentials()

    def _load_env_credentials(self) -> None:
        """Load credentials from .env file."""
        try:
            from dotenv import load_dotenv
            import os
            
            env_path = Path(".env")
            if env_path.exists():
                load_dotenv(env_path)
                self.sender_email = os.getenv("SENDER_EMAIL")
                self.sender_password = os.getenv("SENDER_PASSWORD")
                
                if not self.sender_email or not self.sender_password:
                    logger.warning(
                        "Email credentials not found in .env file. "
                        "Please set SENDER_EMAIL and SENDER_PASSWORD"
                    )
        except ImportError:
            logger.warning("python-dotenv not fully available")

    def send_notification(
        self,
        recipient_email: str,
        availability: DailyAvailability,
    ) -> bool:
        """
        Send email notification about new per-day availability.

        Args:
            recipient_email: Email to send to
            availability: Dict mapping date strings to sets of accommodation names

        Returns:
            True if email sent successfully, False otherwise
        """
        if not self.sender_email or not self.sender_password:
            logger.error("Cannot send email: credentials not configured")
            return False

        try:
            message = MIMEMultipart("alternative")
            message["Subject"] = "🎉 Björsäs Booking Alert - New Availability!"
            message["From"] = self.sender_email
            message["To"] = recipient_email

            total = sum(len(v) for v in availability.values())

            # --- Plain text version ---
            lines = [
                "New accommodation availability at Björsäs!",
                f"({total} accommodation(s) across {len(availability)} day(s))",
                "",
            ]
            for date in sorted(availability):
                lines.append(f"  {date}:")
                for acc in sorted(availability[date]):
                    lines.append(f"    • {acc}")
                lines.append("")

            lines.append("Book at https://boka.bjursas.com/stays?gc-0-adults=2")
            text = "\n".join(lines)

            # --- HTML version ---
            rows_html = ""
            for date in sorted(availability):
                accs_html = "".join(
                    f"<li>{acc}</li>" for acc in sorted(availability[date])
                )
                booking_url = (
                    f"https://boka.bjursas.com/stays"
                    f"?gc-0-adults=2"
                    f"&start={date}"
                )
                rows_html += f"""
                <tr>
                  <td style="vertical-align:top; padding:8px; border-bottom:1px solid #eee;">
                    <strong>{date}</strong><br>
                    <a href="{booking_url}" style="font-size:12px;">Book this date →</a>
                  </td>
                  <td style="vertical-align:top; padding:8px; border-bottom:1px solid #eee;">
                    <ul style="margin:0; padding-left:18px;">{accs_html}</ul>
                  </td>
                </tr>"""

            html = f"""
<html>
  <body style="font-family: Arial, sans-serif;">
    <h2>🎉 Björsäs Booking Alert</h2>
    <p>New availability found! <strong>{total}</strong> accommodation(s) across <strong>{len(availability)}</strong> day(s).</p>

    <table style="border-collapse:collapse; width:100%; max-width:600px;">
      <tr style="background:#f5f5f5;">
        <th style="text-align:left; padding:8px;">Date</th>
        <th style="text-align:left; padding:8px;">Available Types</th>
      </tr>
      {rows_html}
    </table>

    <p style="margin-top:20px;">
      <a href="https://boka.bjursas.com/stays?gc-0-adults=2">
        <strong>Go to Björsäs Booking →</strong>
      </a>
    </p>
  </body>
</html>
"""

            message.attach(MIMEText(text, "plain"))
            message.attach(MIMEText(html, "html"))

            logger.info(f"Sending email to {recipient_email}")
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)

            logger.info("Email sent successfully")
            return True

        except smtplib.SMTPAuthenticationError:
            logger.error(
                "Failed to authenticate with email server. "
                "Check your credentials and that you're using an app password for Gmail."
            )
            return False
        except Exception as e:
            logger.error(f"Failed to send email: {e}")
            return False

    def send_summary(
        self,
        recipient_email: str,
        all_availability: DailyAvailability,
        subject_prefix: str = "Daily Summary",
    ) -> bool:
        """
        Send a summary email showing ALL current availability (or lack thereof).
        Used for startup confirmation and daily summaries.

        Args:
            recipient_email: Email to send to
            all_availability: Full current state (date -> accommodations)
            subject_prefix: Prefix for subject line

        Returns:
            True if email sent successfully, False otherwise
        """
        if not self.sender_email or not self.sender_password:
            logger.error("Cannot send email: credentials not configured")
            return False

        try:
            message = MIMEMultipart("alternative")
            message["From"] = self.sender_email
            message["To"] = recipient_email

            if all_availability:
                total = sum(len(v) for v in all_availability.values())
                message["Subject"] = f"Björsäs {subject_prefix} - {total} accommodation(s) available"

                # --- Plain text ---
                lines = [
                    f"Björsäs Tracker - {subject_prefix}",
                    f"{total} non-camping accommodation(s) across {len(all_availability)} day(s).",
                    "",
                ]
                for date in sorted(all_availability):
                    lines.append(f"  {date}:")
                    for acc in sorted(all_availability[date]):
                        lines.append(f"    • {acc}")
                    lines.append("")
                lines.append("Book at https://boka.bjursas.com/stays?gc-0-adults=2")
                text = "\n".join(lines)

                # --- HTML ---
                rows_html = ""
                for date in sorted(all_availability):
                    accs_html = "".join(
                        f"<li>{acc}</li>" for acc in sorted(all_availability[date])
                    )
                    booking_url = (
                        f"https://boka.bjursas.com/stays"
                        f"?gc-0-adults=2&start={date}"
                    )
                    rows_html += f"""
                    <tr>
                      <td style="vertical-align:top; padding:8px; border-bottom:1px solid #eee;">
                        <strong>{date}</strong><br>
                        <a href="{booking_url}" style="font-size:12px;">Book →</a>
                      </td>
                      <td style="vertical-align:top; padding:8px; border-bottom:1px solid #eee;">
                        <ul style="margin:0; padding-left:18px;">{accs_html}</ul>
                      </td>
                    </tr>"""

                html = f"""
<html>
  <body style="font-family: Arial, sans-serif;">
    <h2>Björsäs Tracker - {subject_prefix}</h2>
    <p><strong>{total}</strong> non-camping accommodation(s) across <strong>{len(all_availability)}</strong> day(s).</p>
    <table style="border-collapse:collapse; width:100%; max-width:600px;">
      <tr style="background:#f5f5f5;">
        <th style="text-align:left; padding:8px;">Date</th>
        <th style="text-align:left; padding:8px;">Available Types</th>
      </tr>
      {rows_html}
    </table>
    <p style="margin-top:20px;"><a href="https://boka.bjursas.com/stays?gc-0-adults=2"><strong>Go to Björsäs Booking →</strong></a></p>
  </body>
</html>
"""
            else:
                message["Subject"] = f"Björsäs {subject_prefix} - Nothing available"
                text = (
                    f"Björsäs Tracker - {subject_prefix}\n\n"
                    "No non-camping accommodations are currently available.\n"
                    "The tracker will keep checking and email you immediately if something opens up.\n\n"
                    "Monitoring: https://boka.bjursas.com/stays?gc-0-adults=2"
                )
                html = f"""
<html>
  <body style="font-family: Arial, sans-serif;">
    <h2>Björsäs Tracker - {subject_prefix}</h2>
    <p>No non-camping accommodations are currently available.</p>
    <p>The tracker will keep checking and email you <strong>immediately</strong> if something opens up.</p>
    <p style="margin-top:20px;"><a href="https://boka.bjursas.com/stays?gc-0-adults=2"><strong>Go to Björsäs Booking →</strong></a></p>
  </body>
</html>
"""

            message.attach(MIMEText(text, "plain"))
            message.attach(MIMEText(html, "html"))

            logger.info(f"Sending summary email to {recipient_email}")
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)

            logger.info("Summary email sent successfully")
            return True

        except Exception as e:
            logger.error(f"Failed to send summary email: {e}")
            return False

    def test_connection(self) -> bool:
        """Test email connection."""
        if not self.sender_email or not self.sender_password:
            logger.error("Email credentials not configured")
            return False

        try:
            logger.info("Testing email connection...")
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
            logger.info("Email connection successful!")
            return True
        except Exception as e:
            logger.error(f"Email connection failed: {e}")
            return False


if __name__ == "__main__":
    notifier = EmailNotifier()
    notifier.test_connection()
