#!/bin/bash
# Setup script for Björsäs Tracker

set -e

echo "================================================"
echo "Björsäs Booking Tracker - Setup"
echo "================================================"
echo ""

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $PYTHON_VERSION"
echo ""

# Create .env from template if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✓ Created .env file"
    echo ""
    echo "⚠️  IMPORTANT: Please edit .env with your Gmail credentials:"
    echo "  1. Open .env in your editor"
    echo "  2. Add your Gmail address (SENDER_EMAIL)"
    echo "  3. Add your Gmail App Password (SENDER_PASSWORD)"
    echo ""
    echo "To get a Gmail App Password:"
    echo "  1. Go to https://myaccount.google.com/apppasswords"
    echo "  2. Select 'Mail' and 'Windows Computer'"
    echo "  3. Copy the generated 16-character password"
    echo "  4. Paste it in .env as SENDER_PASSWORD"
    echo ""
else
    echo "✓ .env file already exists"
    echo ""
fi

# Test imports
echo "Testing Python imports..."
python3 -c "import selenium; import bs4; import apscheduler" 2>/dev/null && \
    echo "✓ All dependencies installed correctly" || \
    echo "✗ Some dependencies missing. Run: pip install -e ."

echo ""
echo "================================================"
echo "Setup complete!"
echo "================================================"
echo ""
echo "Next steps:"
echo "  1. Edit .env with your email credentials"
echo "  2. Run: python main.py"
echo ""
