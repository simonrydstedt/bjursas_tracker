# Quick Start Guide

## 1. Set Up Email Notifications (2 minutes)

### Get Gmail App Password
1. Go to your [Google Account](https://myaccount.google.com/)
2. Click "Security" on the left sidebar
3. Enable "2-Step Verification" if not already enabled
4. Scroll down and click "App passwords"
5. Select:
   - App: **Mail**
   - Device: **Windows Computer** (or your device type)
6. Click "Generate"
7. Copy the 16-character password shown (it's in yellow box)

### Create .env File
1. In the project folder, copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` and replace with your info:
   ```
   SENDER_EMAIL=your-email@gmail.com
   SENDER_PASSWORD=paste-the-16-char-password-here
   ```

3. Save the file

## 2. Run the Tracker

```bash
python main.py
```

You should see:
```
Björsäs Booking Tracker Starting
✓ Testing email connection...
✓ Email connection successful!
Running initial check...
Starting scheduled check...
Tracker started. Checking every 60 minutes
```

The tracker will:
- ✅ Check availability immediately
- ✅ Check again every 60 minutes
- ✅ Email alerts to `cimonrydstedt@gmail.com` when non-camping accommodations are found

## 3. Keep It Running

### Option A: Terminal Session
Keep the terminal open. The tracker runs in your current session.

### Option B: Background Process (Linux/Mac)
```bash
nohup python main.py > tracker.log 2>&1 &
```

### Option C: Systemd Service (Linux)
Create `/etc/systemd/system/bjursas-tracker.service`:
```ini
[Unit]
Description=Björsäs Booking Tracker
After=network.target

[Service]
Type=simple
User=simon
WorkingDirectory=/home/simon/projects/bjursas_tracker
ExecStart=/home/simon/projects/bjursas_tracker/.venv/bin/python main.py
Restart=on-failure
RestartSec=60

[Install]
WantedBy=multi-user.target
```

Then:
```bash
sudo systemctl enable bjursas-tracker
sudo systemctl start bjursas-tracker
sudo systemctl status bjursas-tracker
```

## 4. Monitor Progress

Check the log file:
```bash
tail -f bjursas_tracker.log
```

## Troubleshooting

### "Gmail authentication failed"
- Verify `SENDER_PASSWORD` is the 16-char **app password**, not your regular password
- Check that 2FA is enabled on your Gmail account
- Try manually generating a new app password

### "No Chrome driver found"
- The project will auto-download ChromeDriver
- If it still fails, manually download from [chromedriver.google.com](https://chromedriver.google.com/)

### "Connection timeout"
- Check your internet connection
- The website may be temporarily unavailable
- Check logs: `tail bjursas_tracker.log`

## What to Expect

1. **Initial Run**: Tests connection and runs first check (~30 seconds)
2. **Subsequent Checks**: Every 60 minutes at :00 seconds
3. **Email Alerts**: Sent only when NEW accommodations become available
4. **State Tracking**: Remembers what was available to avoid duplicate alerts

## Customize Check Frequency

Edit `main.py`, line ~30:
```python
CHECK_INTERVAL_MINUTES = 60  # Change this number (in minutes)
```

Examples:
- `15` = Check every 15 minutes
- `30` = Check every 30 minutes
- `120` = Check every 2 hours

## Questions?

Check:
- `bjursas_tracker.log` - Detailed operation logs
- `README.md` - Full documentation
