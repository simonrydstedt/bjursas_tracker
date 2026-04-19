#!/bin/bash
# Quick test script to verify everything is working

echo "Björsäs Tracker - Quick Verification"
echo "===================================="
echo ""

# Test Python version
echo "1. Checking Python..."
python3 --version
if [ $? -eq 0 ]; then echo "   ✓ Python found"; else echo "   ✗ Python not found"; exit 1; fi
echo ""

# Test imports
echo "2. Testing Python imports..."
python3 -c "import selenium; import bs4; import apscheduler" 2>/dev/null
if [ $? -eq 0 ]; then echo "   ✓ All dependencies installed"; else echo "   ✗ Missing dependencies"; fi
echo ""

# Check .env file
echo "3. Checking configuration..."
if [ -f .env ]; then
    echo "   ✓ .env file exists"
    EMAIL=$(grep "SENDER_EMAIL" .env | cut -d'=' -f2 | xargs)
    if [ ! -z "$EMAIL" ] && [ "$EMAIL" != "your-email@gmail.com" ]; then
        echo "   ✓ Email configured: $EMAIL"
    else
        echo "   ✗ Email not configured in .env"
    fi
else
    echo "   ✗ .env file not found"
    echo "     Run: cp .env.example .env"
fi
echo ""

# Check configuration file
echo "4. Checking tracker configuration..."
python3 -c "from config import CHECK_IN_DATE, CHECK_OUT_DATE, NOTIFICATION_EMAIL; print(f'   Check-in: {CHECK_IN_DATE}'); print(f'   Check-out: {CHECK_OUT_DATE}'); print(f'   Notify: {NOTIFICATION_EMAIL}')"
echo ""

echo "===================================="
echo "Verification complete!"
echo ""
echo "Next steps:"
echo "  1. Edit .env with your Gmail credentials"
echo "  2. Run: python main.py"
echo "  3. Check bjursas_tracker.log for details"
