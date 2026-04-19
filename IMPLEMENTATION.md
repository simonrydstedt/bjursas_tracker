# Björsäs Tracker - Complete Implementation

Your booking tracker has been successfully created! Here's what you have:

## 📋 Summary

A fully functional web scraper that:
- ✅ Monitors Björsäs booking site daily
- ✅ Checks availability for Feb 20 - March 7, 2027
- ✅ Filters out "campingplatser" (camping spots)
- ✅ Sends email alerts when non-camping accommodations are found
- ✅ Runs automatically (configurable intervals)
- ✅ Tracks state to avoid duplicate notifications

---

## 🚀 Getting Started (5 minutes)

### Step 1: Create .env File
```bash
cp .env.example .env
```

### Step 2: Add Gmail Credentials
1. Go to https://myaccount.google.com/apppasswords (Google Account Settings)
2. Select App: **Mail**, Device: **Windows Computer**
3. Copy the 16-character password
4. Edit `.env`:
   ```
   SENDER_EMAIL=your-email@gmail.com
   SENDER_PASSWORD=the-16-char-password
   ```

### Step 3: Run the Tracker
```bash
python main.py
```

That's it! The tracker will now:
- Check immediately
- Continue checking every 60 minutes
- Send emails to `cimonrydstedt@gmail.com` when new accommodations appear

---

## 📁 Project Structure

```
bjursas_tracker/
├── main.py                  # Scheduler & entry point
├── scraper.py              # Web scraping logic
├── email_notifier.py        # Email notifications
├── config.py               # Easy customization
├── test.py                 # Testing utilities
├── verify.sh               # Setup verification
├── setup.sh                # Initial setup helper
├── .env.example            # Credentials template
├── .gitignore              # Git ignore rules
├── README.md               # Full documentation
├── QUICKSTART.md           # Quick setup guide
└── pyproject.toml          # Dependencies
```

---

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# Change check dates
CHECK_IN_DATE = "2027-02-20"
CHECK_OUT_DATE = "2027-03-07"

# Change notification recipient
NOTIFICATION_EMAIL = "cimonrydstedt@gmail.com"

# Change check interval (in minutes)
CHECK_INTERVAL_MINUTES = 60

# Or use cron schedule (leave CHECK_INTERVAL_MINUTES if using this)
CRON_SCHEDULE = None  # "0 9 * * *" for daily at 9 AM

# Exclude other accommodation types
EXCLUDED_ACCOMMODATIONS = ["campingplatser"]
```

---

## 🔧 Features

### Smart State Tracking
- Remembers all accommodations seen before
- Only alerts on NEW availability
- No duplicate notifications

### Flexible Scheduling
- **Interval**: Check every N minutes (default: 60)
- **Cron**: Custom schedules like "9 AM daily"

### Robust Web Scraping
- Uses Selenium for JavaScript-heavy sites
- Auto-downloads ChromeDriver
- Handles date pickers and dynamic content
- Smart HTML parsing for accommodation extraction

### Email Notifications
- HTML-formatted messages
- Direct booking links
- Professional appearance
- Gmail-optimized

### Comprehensive Logging
- File logs: `bjursas_tracker.log`
- Console output
- Detailed error messages
- Easy troubleshooting

---

## 📊 How It Works

1. **Initialization**
   - Loads configuration from `config.py`
   - Validates email credentials
   - Tests email connection
   - Runs initial check

2. **Checking Process**
   - Opens booking site via Selenium
   - Sets check-in/check-out dates
   - Extracts all accommodations
   - Filters out "campingplatser"
   - Compares with previous state
   - Saves current state

3. **Alert System**
   - Detects new accommodations
   - Composes HTML email
   - Sends via Gmail SMTP
   - Logs all activity

4. **Continuous Operation**
   - Runs checks on schedule
   - Handles errors gracefully
   - Maintains log file
   - Updates state file

---

## 🧪 Testing

Run tests to verify setup:

```bash
# Quick verification
bash verify.sh

# Run Python tests
python test.py

# Test scraper alone (takes ~30 seconds)
python scraper.py

# Test email alone
python email_notifier.py
```

---

## 🔑 Important Notes

### Email Setup
⚠️ **Important**: Use Gmail App Password, NOT your regular password
- Regular password won't work for security reasons
- App passwords: https://myaccount.google.com/apppasswords
- Requires 2-Step Verification enabled

### Dates in URL
The tracking dates are hard-coded for Feb 20 - March 7, 2027. To change:
- Edit `config.py`: `CHECK_IN_DATE` and `CHECK_OUT_DATE`

### Persistence Options
Keep tracker running 24/7 with:
- **Terminal**: `python main.py` (manual)
- **Background**: `nohup python main.py &`
- **Systemd**: Create service file (see README.md)
- **Cron**: Schedule hourly checks

---

## 📝 Dependencies

All installed and ready:
- **selenium** - Browser automation
- **beautifulsoup4** - HTML parsing
- **apscheduler** - Task scheduling
- **python-dotenv** - Env variables
- **webdriver-manager** - Auto ChromeDriver
- **requests** - HTTP (optional, built-in)

---

## 🐛 Troubleshooting

### Email not sending?
```bash
# Check if credentials are correct
python email_notifier.py

# View detailed logs
tail -f bjursas_tracker.log
```

### Chrome driver issues?
- Automatically downloaded by `webdriver-manager`
- Check: `which chromedriver` or `chromedriver --version`

### No accommodations found?
- Site structure might have changed
- Check HTML parsing in `scraper.py`
- Run `python test.py` for tests

### Check status
```bash
# View all log output
cat bjursas_tracker.log

# Follow live logs
tail -f bjursas_tracker.log
```

---

## 📞 Quick Commands

```bash
# Start tracking
python main.py

# Run tests
python test.py

# Verify setup
bash verify.sh

# View logs
tail -f bjursas_tracker.log

# Edit configuration
nano config.py

# Edit credentials
nano .env
```

---

## 🎯 Next Steps

1. ✅ **Create .env** with Gmail credentials
2. ✅ **Run verification**: `bash verify.sh`
3. ✅ **Start tracking**: `python main.py`
4. ✅ **Monitor logs**: `tail -f bjursas_tracker.log`
5. ✅ **Set up persistence** (optional, see README.md)

---

## 📚 Documentation

- **QUICKSTART.md** - Fast setup guide (this file)
- **README.md** - Full documentation
- **config.py** - Configuration options
- **Code comments** - Inline documentation

---

## ✨ What's Included

| File | Purpose |
|------|---------|
| `main.py` | Scheduler & entry point |
| `scraper.py` | Web scraping logic |
| `email_notifier.py` | Email sender |
| `config.py` | Configuration |
| `test.py` | Testing utilities |
| `setup.sh` | Setup assistant |
| `verify.sh` | Verification script |
| `README.md` | Full docs |
| `QUICKSTART.md` | This file |
| `.env.example` | Credentials template |
| `pyproject.toml` | Python dependencies |

---

**You're all set! Start with `cp .env.example .env`, add your email credentials, then run `python main.py`** 🚀
