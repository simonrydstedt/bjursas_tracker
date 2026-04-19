# 🎉 Björsäs Tracker - Installation Complete!

Your booking tracker has been successfully set up and is ready to use! Here's everything that was created:

---

## 📦 What's Been Created

### Core Modules
- **main.py** - Scheduler and entry point (run this to start)
- **scraper.py** - Web scraper for Björsäs booking site
- **email_notifier.py** - Email notification system
- **config.py** - Easy configuration file

### Configuration
- **.env.example** - Email credential template (copy and fill in)
- **pyproject.toml** - Python dependencies (all installed)

### Utilities
- **test.py** - Testing and verification tools
- **setup.sh** - Bash setup helper
- **verify.sh** - Quick verification script

### Documentation
- **README.md** - Complete documentation
- **QUICKSTART.md** - Fast setup guide
- **IMPLEMENTATION.md** - How everything works
- **TROUBLESHOOTING.md** - Problem solving guide

### Configuration Files
- **.gitignore** - Git ignore rules (auto-exclude .env, logs, etc)
- **pyproject.toml** - Already includes all dependencies

---

## ⚡ Quick Start (3 Steps)

### 1️⃣ Create Credentials File
```bash
cp .env.example .env
```

### 2️⃣ Add Your Gmail Details
Edit `.env`:
```
SENDER_EMAIL=your-email@gmail.com
SENDER_PASSWORD=your-16-char-app-password
```

Get App Password from: https://myaccount.google.com/apppasswords

### 3️⃣ Start the Tracker
```bash
python main.py
```

Done! ✅ The tracker will:
- Check immediately
- Check every hour (configurable)
- Send emails to `cimonrydstedt@gmail.com`

---

## 📋 What It Does

✅ **Monitors**: Björsäs booking site  
✅ **Dates**: February 20 - March 7, 2027  
✅ **Filters**: Excludes "campingplatser" (camping spots)  
✅ **Alerts**: Emails you when other accommodations become available  
✅ **Smart**: Only alerts on new availability (no duplicates)  
✅ **Automatic**: Runs continuously on schedule  

---

## 🔑 Key Features

| Feature | Details |
|---------|---------|
| **Scheduling** | Every 60 minutes (customizable) |
| **Email** | HTML formatted, direct booking links |
| **State Tracking** | Remembers all previously seen accommodations |
| **Headless Scraping** | Uses Selenium with Chrome |
| **Auto Driver** | Automatically downloads ChromeDriver |
| **Logging** | Complete logs to file and console |
| **Flexible Config** | Easy to modify via `config.py` |
| **Error Handling** | Graceful error handling and recovery |

---

## 📁 File Guide

### Start Here
| File | Purpose |
|------|---------|
| **QUICKSTART.md** | 5-minute setup guide |
| **.env.example** | Copy this, fill in your email |
| **main.py** | Run this to start |

### Reference
| File | Purpose |
|------|---------|
| **config.py** | Customize dates, intervals, recipients |
| **README.md** | Full documentation |
| **IMPLEMENTATION.md** | How it works (detailed) |
| **TROUBLESHOOTING.md** | Problem solving guide |

### Testing
| File | Purpose |
|------|---------|
| **test.py** | Run tests: `python test.py` |
| **verify.sh** | Quick verification: `bash verify.sh` |
| **setup.sh** | Setup helper: `bash setup.sh` |

### Code
| File | Purpose |
|------|---------|
| **scraper.py** | Web scraping logic |
| **email_notifier.py** | Email sending |
| **main.py** | Scheduling & orchestration |

---

## 🚀 Running the Tracker

### Option 1: Interactive Terminal (Simple)
```bash
python main.py
```
Keep terminal open, tracker runs in foreground.

### Option 2: Background (Linux/Mac)
```bash
nohup python main.py > tracker.log 2>&1 &
```

### Option 3: Systemd Service (Linux - Persistent)
See README.md for complete systemd setup.

### Option 4: Cron Job
Add to crontab for specific times:
```bash
0 */4 * * * cd /home/simon/projects/bjursas_tracker && python main.py
```

---

## ⚙️ Customization

All easy settings in `config.py`:

```python
# Change which dates to monitor
CHECK_IN_DATE = "2027-02-20"
CHECK_OUT_DATE = "2027-03-07"

# Change who gets notified
NOTIFICATION_EMAIL = "your-email@gmail.com"

# Change check frequency (minutes)
CHECK_INTERVAL_MINUTES = 60

# Or use cron schedule
CRON_SCHEDULE = "0 9 * * *"  # Daily at 9 AM

# Add more exclusions
EXCLUDED_ACCOMMODATIONS = ["campingplatser", "other-type"]
```

---

## 📊 Monitoring

### View Logs
```bash
# See all activity
cat bjursas_tracker.log

# Follow live logs
tail -f bjursas_tracker.log

# See only errors
grep ERROR bjursas_tracker.log
```

### Check Status
```bash
# Is it running?
ps aux | grep main.py

# Is everything configured?
bash verify.sh
```

---

## ✨ What's Installed

All Python dependencies are already installed:
- ✅ selenium - Web automation
- ✅ beautifulsoup4 - HTML parsing
- ✅ apscheduler - Task scheduling
- ✅ python-dotenv - Environment variables
- ✅ webdriver-manager - Auto-download ChromeDriver
- ✅ requests - HTTP requests

---

## 🎯 Next Steps

1. **Right now**:
   ```bash
   cp .env.example .env
   # Edit .env with your Gmail details
   ```

2. **Then start**:
   ```bash
   python main.py
   ```

3. **Verify it works**:
   - Check console for "Email connection successful"
   - Wait for initial check
   - Watch logs: `tail -f bjursas_tracker.log`

4. **Make it persistent** (optional):
   - Run in background or systemd service
   - See README.md for full details

---

## 🔒 Security

✅ **Credentials**: Stored locally in `.env` (in .gitignore)  
✅ **App Password**: Uses Gmail App Password, not your regular password  
✅ **No Cloud**: Everything runs locally on your computer  
✅ **Safe**: No weird scripts or sketchy dependencies  

---

## 📞 Help

### Quick Fixes
```bash
# Test mail
python email_notifier.py

# Test scraper
python test.py

# Verify setup
bash verify.sh

# Reset state
rm accommodation_state.json
```

### Documentation
- Stuck? → See `TROUBLESHOOTING.md`
- Want details? → See `README.md`
- Confused? → See `QUICKSTART.md`

---

## ⏱️ Timeline

**You now have a tracker that will:**

- ✅ Run constantly (day & night)
- ✅ Check every hour (by default)
- ✅ Alert only on NEW availability
- ✅ Email instantly when found
- ✅ Track state to avoid duplicates
- ✅ Log everything for debugging

---

## 🎁 Bonus Tips

### Email App Password (if needed)
1. Go to https://myaccount.google.com/
2. Click "Security"
3. Scroll to "App passwords"
4. Select Mail, Windows Computer
5. Copy 16-char password
6. Paste in `.env` as `SENDER_PASSWORD`

### Check Different Dates
Edit `config.py`:
```python
CHECK_IN_DATE = "2027-03-15"
CHECK_OUT_DATE = "2027-03-22"
```

### Check More Frequently
Edit `config.py`:
```python
CHECK_INTERVAL_MINUTES = 15  # Every 15 minutes
```

### Run at Specific Times Only
Edit `config.py`:
```python
CRON_SCHEDULE = "0 9,13,17,21 * * *"  # 9am, 1pm, 5pm, 9pm
```

---

## 🏁 Ready?

```bash
# Copy credentials template
cp .env.example .env

# Edit with your details (Ctrl+X to save in nano)
nano .env

# Start the tracker!
python main.py
```

**Emails will be sent to:** `cimonrydstedt@gmail.com`  
**When:** Non-camping accommodation becomes available for Feb 20-Mar 7, 2027  
**How often:** Every hour (or custom interval)  

---

**Your tracker is ready to go! 🚀**

Questions? Check the documentation files or search the logs.
