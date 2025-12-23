# 🚀 Quick Reference Guide

## 5-Minute Setup

### 1. Install Dependencies
```bash
pip install reportlab
```

### 2. Create Your Events File
Create a file named `birthdays.txt`:
```
Title="My Calendar 2026"

January, 6, Birthday, John Doe
January, 15, Birthday, Jane Smith
March, 20, Anniversary, Wedding Day
```

### 3. Run the Script
```bash
python "Personalised Calendar.py"
```

### 4. View Your Calendar
Open `Friends_Calendar_2026.pdf`

---

## File Format Cheat Sheet

```
Title="Your Calendar Title"

Month, Day, Event Type, Name
```

**Valid Month Names:**
January, February, March, April, May, June, July, August, September, October, November, December

**Valid Days:** 1-31 (depending on month)

**Event Types:** Birthday, Anniversary, Holiday, or any custom type

**Examples:**
```
January, 1, Holiday, New Year
March, 14, Birthday, Pi Day Celebration
July, 4, Holiday, Independence Day
December, 25, Holiday, Christmas
```

---

## Configuration Options

Edit these in `Personalised Calendar.py`:

```python
# Change the year
YEAR = 2027

# Change input file name
INPUT_FILE = "my_events.txt"

# Change output file name
OUTPUT_FILENAME = f"MyCalendar_{YEAR}.pdf"
```

---

## Troubleshooting Quick Fix

| Issue | Solution |
|-------|----------|
| File not found | Ensure `birthdays.txt` is in same directory as script |
| Events not showing | Check date format: `Month, Day, Type, Name` |
| Month not visible | Check your PDF viewer zoom level |
| Font issues | Update your PDF viewer to latest version |

---

## Tips & Tricks

✨ **Pro Tips:**
- Use comments (`#`) to organize your events file
- Keep names under 15 characters for best display
- Use full month names (not abbreviated)
- One blank line after the title line is recommended
- Event type can be anything (Birthday, Anniversary, Holiday, etc.)

🎨 **Customization:**
- Each month has unique colors
- Day-of-week headers are color-coded
- Birthday events get special cake icons
- Legend is included on every month page

📄 **Printing:**
- Use landscape orientation
- Select "Fit to Page" in printer settings
- Use quality paper for best results

---

## Visual Elements

### Icons Used
- 🎂 = Birthday Event (with decorative cake icon)
- 📅 = Other Events
- Colored Background = Event Day

### Color-Coded Days
- 🔴 Monday - Red
- 🔵 Tuesday - Teal
- 🟡 Wednesday - Yellow
- 🟢 Thursday - Mint
- 🟣 Friday - Pink
- 🟤 Saturday - Green
- 🟠 Sunday - Peach

---

## Example Events File

```
Title="Family & Friends Calendar 2026"

# New Year
January, 1, Holiday, New Year's Day

# Birthdays
January, 6, Birthday, A. R. Rahman
January, 16, Birthday, Vijay Sethupathi
February, 14, Holiday, Valentine's Day

# Special Days
March, 17, Birthday, St. Patrick's Day
April, 22, Holiday, Earth Day

# Family Events
May, 15, Anniversary, Wedding Anniversary
July, 4, Holiday, Independence Day
December, 25, Holiday, Christmas
```

---

## Output Details

**PDF File Contains:**
- 1 Cover Page (with title and decorations)
- 12 Month Pages (one per month)
- Total: 13 pages in landscape format
- Ready to print or share

**File Location:**
- Saved in the same directory as the script
- Default name: `Friends_Calendar_2026.pdf`

---

## Command Reference

```bash
# Generate calendar for current config
python "Personalised Calendar.py"

# Quick help
python -c "import Personalised Calendar; help(generate_pdf)"

# Check Python version
python --version

# Install requirements
pip install reportlab

# Upgrade reportlab
pip install --upgrade reportlab
```

---

## Common Use Cases

### 1. Family Birthdays Calendar
```
Title="Family Birthdays 2026"
January, 1, Birthday, Mom
January, 15, Birthday, Dad
February, 20, Birthday, Sister
```

### 2. Company Events Calendar
```
Title="Company Events & Holidays 2026"
January, 1, Holiday, New Year
March, 17, Team Building, Office Party
June, 19, Holiday, Father's Day
```

### 3. Anniversary & Celebration Calendar
```
Title="Our Special Days 2026"
March, 15, Anniversary, Our Wedding
June, 20, Birthday, Baby's Birthday
December, 25, Holiday, Christmas
```

---

## Need Help?

1. Check the README.md for detailed documentation
2. Review birthdays_example.txt for format examples
3. Check CONTRIBUTING.md for development info
4. See LICENSE file for usage terms

---

## Version Info

- **Latest Version:** 2.0
- **Python Required:** 3.7+
- **Main Dependency:** reportlab
- **License:** MIT

---

**Happy Calendar Creating!** 🎉

*Last Updated: December 2025*
