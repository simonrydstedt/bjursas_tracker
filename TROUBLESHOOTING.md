# Troubleshooting Guide

## Common Issues & Solutions

### 1. Email Not Working

#### Error: "Gmail authentication failed"
```
smtplib.SMTPAuthenticationError: (<534>, ...)
```

**Cause**: Wrong email credentials

**Solution**:
- ✅ Use Gmail **App Password** (not regular password)
- ✅ Get it from: https://myaccount.google.com/apppasswords
- ✅ Must have 2-Step Verification enabled
- ✅ Double-check `.env` for typos

**Test**:
```bash
python email_notifier.py
```

---

#### Error: "Connection refused" or "timeout"
**Cause**: Network issue or Gmail server down

**Solution**:
- Check internet connection
- Verify firewall allows SMTP (port 587)
- Try manual Gmail login to verify account access
- Check if Gmail is down: https://www.google.com/appsstatus

---

### 2. Scraper Issues

#### No accommodations found
**Cause**: Website structure changed or bad selectors

**Solution**:
1. Check logs:
   ```bash
   tail bjursas_tracker.log
   ```

2. Run test:
   ```bash
   python test.py
   ```

3. Update selectors in `scraper.py` if site changed

4. Manually visit https://boka.bjursas.com/stays to verify site is up

---

#### Chrome driver errors
```
chromedriver not found
No suitable chrome driver found
```

**Solution**:
- Package auto-downloads ChromeDriver via `webdriver-manager`
- If fails, manually install:
  ```bash
  pip install webdriver-manager --upgrade
  ```

- Or download manually from: https://chromedriver.google.com/
  1. Download your Chrome version
  2. Place in project directory
  3. Update `scraper.py` path if needed

---

#### "Connection timeout" during scraping
**Cause**: Website slow or blocking requests

**Solution**:
- Increase timeout in `config.py`:
  ```python
  SCRAPER_TIMEOUT_SECONDS = 60  # Increase from 30
  ```

- Reduce check frequency to be more polite:
  ```python
  CHECK_INTERVAL_MINUTES = 120  # Check every 2 hours
  ```

---

### 3. Configuration Issues

#### Wrong dates are being checked
**Solution**:
Edit `config.py`:
```python
CHECK_IN_DATE = "2027-02-20"    # Your date
CHECK_OUT_DATE = "2027-03-07"   # Your date
```

---

#### Notifications going to wrong email
**Solution**:
Edit `config.py`:
```python
NOTIFICATION_EMAIL = "correct-email@gmail.com"
```

---

#### Too many/too few checks
**Solution**:
Edit `config.py`:
```python
CHECK_INTERVAL_MINUTES = 30  # Check every 30 minutes
```

Or use cron for specific times:
```python
CRON_SCHEDULE = "0 9,14,19 * * *"  # 9 AM, 2 PM, 7 PM
```

---

### 4. State/Logging Issues

#### Keeping getting same notifications
**Cause**: State file corrupted

**Solution**:
```bash
# Delete state file to reset
rm accommodation_state.json

# Next run will treat all as "new"
```

---

#### Log file too large
**Solution**:
```bash
# Clear log
> bjursas_tracker.log

# Or rotate
mv bjursas_tracker.log bjursas_tracker.log.old
```

---

### 5. Python/Environment Issues

#### "ModuleNotFoundError: No module named 'selenium'"
**Cause**: Dependencies not installed or wrong Python env

**Solution**:
```bash
# Reinstall dependencies
pip install -e .

# Or manually
pip install selenium beautifulsoup4 apscheduler python-dotenv webdriver-manager
```

---

#### Python version too old
**Cause**: Requires Python 3.12+

**Solution**:
```bash
python3 --version  # Check version

# Upgrade Python or use newer version
python3.12 --version
```

---

### 6. Permission Issues

#### "Permission denied" running scripts
**Solution**:
```bash
chmod +x main.py
chmod +x setup.sh
chmod +x verify.sh
chmod +x test.py
```

---

#### ".venv/bin/python: permission denied"
**Solution**:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

---

### 7. Running Issues

#### "Address already in use"
**Cause**: Another instance of tracker is running

**Solution**:
```bash
# Find the process
ps aux | grep main.py

# Kill it
kill -9 <PID>

# Then start new instance
python main.py
```

---

#### Process won't start
**Cause**: Missing dependencies or syntax error

**Solution**:
1. Test imports:
   ```bash
   python -c "import selenium; import bs4; import apscheduler"
   ```

2. Run verification:
   ```bash
   bash verify.sh
   ```

3. Check for syntax errors:
   ```bash
   python -m py_compile main.py scraper.py email_notifier.py
   ```

---

### 8. Gmail App Password Issues

#### Can't find App Passwords option
**Cause**: 2-Step Verification not enabled

**Solution**:
1. Go to https://myaccount.google.com/security
2. Find "2-Step Verification"
3. Click "Get Started"
4. Follow verification process
5. Then access App Passwords: https://myaccount.google.com/apppasswords

---

#### App password won't work
**Solution**:
- Generate new password (old ones expire)
- Copy entire 16-character string (no spaces needed)
- Paste into `.env` without quotes:
  ```
  SENDER_PASSWORD=abcd1234efgh5678
  ```

---

### 9. Testing Commands

```bash
# Test email only
python -c "from email_notifier import EmailNotifier; EmailNotifier().test_connection()"

# Test scraper HTML parsing
python test.py

# Test full config
python -c "from config import *; print(f'Check-in: {CHECK_IN_DATE}, Check-out: {CHECK_OUT_DATE}')"

# Test imports
python -c "import selenium; import bs4; import apscheduler; print('✓ OK')"

# Dry run (check without sending email)
# Modify main.py temporarily to skip notification
```

---

### 10. Getting Help

```bash
# View full logs
cat bjursas_tracker.log

# View last errors
grep ERROR bjursas_tracker.log

# Live logs
tail -f bjursas_tracker.log

# Check configuration
cat .env
python config.py
```

---

## Common Log Messages

| Message | Meaning |
|---------|---------|
| ✓ Email connection successful | Setup is working |
| No new accommodations found | Ran check, nothing new |
| New accommodations found | Alert email being sent |
| Scraper error | Website issue, try again later |
| Failed to authenticate | Wrong email credentials |

---

## Quick Fixes Checklist

- [ ] `.env` file exists and has correct credentials
- [ ] Using Gmail App Password (not regular password)
- [ ] 2-Step Verification enabled on Gmail
- [ ] Python 3.12+ installed
- [ ] All dependencies installed: `pip install -e .`
- [ ] Dates in `config.py` are correct
- [ ] Chrome installed (auto-downloads driver)
- [ ] Network connection is working
- [ ] No other instance of tracker running
- [ ] Check logs for specific error: `tail bjursas_tracker.log`

---

## When All Else Fails

1. **Clean restart**:
   ```bash
   rm accommodation_state.json
   rm bjursas_tracker.log
   python main.py
   ```

2. **Reinstall dependencies**:
   ```bash
   pip uninstall -y selenium beautifulsoup4 apscheduler python-dotenv webdriver-manager
   pip install -e .
   ```

3. **Check Python**:
   ```bash
   python3 --version
   which python3
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. **Test email manually**:
   ```python
   import smtplib
   with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
       smtp.starttls()
       smtp.login("your-email@gmail.com", "your-app-password")
       print("✓ Email works!")
   ```

---

**Still stuck?** Check the logs with `tail -f bjursas_tracker.log` for specific error messages.
