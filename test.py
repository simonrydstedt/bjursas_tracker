"""Test module for the Björsäs tracker."""

import logging
from scraper import scrape_availability, extract_accommodations
from email_notifier import EmailNotifier
from bs4 import BeautifulSoup

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def test_scraper():
    """Test the scraper with actual dates."""
    print("\n" + "=" * 60)
    print("Testing Björsäs Tracker Scraper")
    print("=" * 60 + "\n")
    
    print("Testing scraper with dates: 2027-02-20 to 2027-03-07")
    print("(Checking for non-camping accommodations)\n")
    
    try:
        accommodations = scrape_availability("2027-02-20", "2027-03-07")
        
        if accommodations:
            print(f"✓ Found {len(accommodations)} accommodations:")
            for acc in sorted(accommodations):
                print(f"  • {acc}")
        else:
            print("✗ No accommodations found (site may have changed structure)")
        
    except Exception as e:
        logger.error(f"Scraper test failed: {e}")
        print(f"✗ Scraper error: {e}")


def test_email():
    """Test email configuration."""
    print("\n" + "=" * 60)
    print("Testing Email Configuration")
    print("=" * 60 + "\n")
    
    notifier = EmailNotifier()
    
    if not notifier.sender_email or not notifier.sender_password:
        print("✗ Email credentials not configured")
        print("\nTo set up email notifications:")
        print("  1. Create a .env file (copy from .env.example)")
        print("  2. Add your Gmail address and App Password")
        print("  3. Save the file")
        return
    
    print(f"Sender email: {notifier.sender_email}")
    print("Testing connection to Gmail SMTP server...\n")
    
    if notifier.test_connection():
        print("✓ Email configuration successful!")
    else:
        print("✗ Email configuration failed")
        print("  Check your credentials in .env")


def test_html_parsing():
    """Test HTML parsing with sample content."""
    print("\n" + "=" * 60)
    print("Testing HTML Parsing")
    print("=" * 60 + "\n")
    
    # Sample HTML similar to Björsäs site
    sample_html = """
    <html>
        <a href="/cabindetail/123/dubbelrum">Dubbelrum</a>
        <a href="/cabindetail/124/campingplatser-drop-in">Campingplatser Drop-In</a>
        <a href="/cabindetail/125/komfort-premium">Komfort Premium</a>
        <h2>Stuga i Gustav Vasa-byn med bastu</h2>
        <h3>Campingplatser N32-N37</h3>
    </html>
    """
    
    soup = BeautifulSoup(sample_html, "html.parser")
    from scraper import extract_accommodations
    
    accommodations = extract_accommodations(soup)
    
    print(f"Found {len(accommodations)} accommodations:")
    for acc in sorted(accommodations):
        print(f"  • {acc}")
    
    # Check if camping was excluded
    has_camping = any("camping" in acc.lower() for acc in accommodations)
    if not has_camping:
        print("\n✓ Successfully filtered out campingplatser")
    else:
        print("\n✗ Camping accommodations not filtered")


if __name__ == "__main__":
    test_email()
    test_html_parsing()
    # Uncomment to test actual scraping (takes ~30 seconds):
    # test_scraper()
    
    print("\n" + "=" * 60)
    print("Tests complete")
    print("=" * 60 + "\n")
