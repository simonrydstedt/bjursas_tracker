# Björsäs Booking Tracker

A Python-based web scraper that monitors accommodation availability at [Björsäs](https://boka.bjursas.com/) for specific dates and sends email notifications when non-camping accommodations become available.

## Features

- 🔍 **Automated Scraping**: Continuously monitors Björsäs booking site for specific date ranges
- 📧 **Email Alerts**: Sends notifications when new accommodations become available (excluding camping spots)
- ⏰ **Scheduled Checks**: Configurable check intervals (default: hourly)
- 🔐 **Secure**: Uses environment variables for credential management
- 📊 **State Tracking**: Remembers previously seen accommodations to detect new availability
- 📝 **Logging**: Comprehensive logging to both file and console

## Setup

### 1. Install Dependencies

The project requires Python 3.12+. Install all dependencies:

```bash
pip install -e .
```

### 2. Configure Email Notifications

To receive notifications, you'll need Gmail credentials:

1. **Create a Gmail App Password** (required for security):
   - Go to [Google Account Settings](https://myaccount.google.com/)
   - Navigate to "Security" → "App passwords"
   - Select "Mail" and "Windows Computer" (or your device type)
   - Generate a 16-character password
   - Copy the password

2. **Create a `.env` file** in the project root:
   ```bash
   cp .env.example .env
   ```

3. **Edit `.env`** with your credentials:
   ```
   SENDER_EMAIL=your-email@gmail.com
   SENDER_PASSWORD=your-16-character-app-password
   ```

### 3. Run the Tracker

Start the tracker:

```bash
python main.py
```

The tracker will:
1. Test the email connection
2. Run an initial check immediately
3. Continue checking every hour (configurable)
4. Send emails to `cimonrydstedt@gmail.com` when non-camping accommodations are found

## Configuration

You can customize the tracker by editing `main.py`:

```python
RECIPIENT_EMAIL = "your-email@gmail.com"  # Change notification recipient
CHECK_INTERVAL_MINUTES = 60                # Change check frequency (in minutes)
```

## What It Monitors

- **Dates**: February 20, 2027 to March 7, 2027
- **Guests**: 2 people
- **Excluded**: Camping spots (campingplatser)
- **Included**: Cabins, apartments, rooms, and premium accommodations

## How It Works

1. **Scraping**: Uses Selenium to navigate the booking site and simulate user interactions
2. **Filtering**: Extracts accommodation names and filters out "campingplatser"
3. **Change Detection**: Compares current availability against previously seen accommodations
4. **Notifications**: Sends HTML email with available options and direct booking link
5. **State Management**: Stores known accommodations to avoid duplicate notifications

## File Structure

```
bjursas_tracker/
├── main.py                    # Scheduler and main entry point
├── scraper.py                 # Web scraping logic
├── email_notifier.py          # Email notification module
├── accommodation_state.json   # State file (created by scraper)
├── bjursas_tracker.log        # Activity log (created during run)
├── .env                       # Credentials (create from .env.example)
├── .env.example               # Example env file
├── pyproject.toml             # Project dependencies
└── README.md                  # This file
```

## Troubleshooting

### Email not sending?
- Verify credentials in `.env`
- Ensure you're using a Gmail App Password (not your regular password)
- Check `bjursas_tracker.log` for detailed error messages

### Scraper not finding accommodations?
- The website structure may have changed - check logs for errors
- May need to update CSS selectors in `scraper.py`
- Ensure you have a stable internet connection

### Chrome driver issues?
- The project uses `webdriver-manager` to auto-install ChromeDriver
- If issues persist, manually download ChromeDriver matching your Chrome version

## Requirements

- Python 3.12+
- Google account with Gmail (for notifications)
- Chrome/Chromium browser installed

## Dependencies

- `selenium` - Web automation and scraping
- `beautifulsoup4` - HTML parsing
- `requests` - HTTP requests
- `apscheduler` - Task scheduling
- `python-dotenv` - Environment variable management
- `webdriver-manager` - Automatic ChromeDriver management

## License

This project is provided as-is for personal use.

## Notes

- Set up systemd service or cron job for persistent background execution
- The tracker respects rate limits and includes delays between requests
- Email notifications are HTML formatted for better readability
