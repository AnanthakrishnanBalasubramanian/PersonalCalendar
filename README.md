# 📅 Personalized Calendar Generator

A feature-rich Python application that generates beautiful, customized PDF calendars with event management, elegant styling, and visual enhancements.

![Python](https://img.shields.io/badge/Python-3.7%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

## 🌟 Features

✨ **Beautiful Design**
- Elegant, professional-looking calendar layout
- Landscape orientation for better readability
- Month-specific color palettes for visual variety
- Decorative elements and animations

🎂 **Event Management**
- Support for multiple event types (Birthday, Anniversary, etc.)
- Custom calendar title from input file
- Color-coded event highlighting
- Decorative birthday cake icons
- Up to 2 events per day display

🎨 **Visual Enhancements**
- Colorful day-of-week headers
- High contrast text for accessibility
- Professional typography
- Visual legend explaining symbols
- Gradient backgrounds and decorative circles

📄 **PDF Output**
- Single PDF file with 13 pages (1 cover + 12 months)
- Landscape orientation (11" × 8.5")
- Optimized spacing and readability
- Print-friendly design

---

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- `reportlab` library (for PDF generation)

### Installation

1. **Clone or download the project:**
   ```bash
   git clone https://github.com/yourusername/PersonalCalendar.git
   cd PersonalCalendar
   ```

2. **Install required dependencies:**
   ```bash
   pip install reportlab
   ```

3. **Create the events file** (`birthdays.txt`) in the same directory

4. **Run the script:**
   ```bash
   python "Personalised Calendar.py"
   ```

---

## 📝 Usage

### Step 1: Set Up the Events File

Create a file named `birthdays.txt` in the same directory as the script.

### Step 2: Format Your Events

Add events to `birthdays.txt` in the following format:

```
Title="Your Custom Calendar Title"

Month, Day, Event Type, Name
Month, Day, Event Type, Name
...
```

**Example:**
```
Title="Family Birthdays & Celebrations 2026"

January, 6, Birthday, A. R. Rahman
January, 16, Birthday, Vijay Sethupathi
March, 15, Birthday, John Doe
May, 20, Anniversary, Wedding Day
```

### Step 3: Configure the Calendar

Edit the configuration section in the Python file:

```python
YEAR = 2026  # Change this to your desired year
```

### Step 4: Generate the Calendar

Run the script:
```bash
python "Personalised Calendar.py"
```

The calendar will be generated as `Friends_Calendar_2026.pdf`

---

## 📋 File Format Details

### Input File: `birthdays.txt`

**Required Format:**
```
Title="Your Calendar Title"

Month, Day, Event Type, Name
```

**Rules:**
- The title line is optional (uses default if not provided)
- Leave one blank line after the title
- Use full month names: January, February, March, etc.
- Day must be a valid day number (1-31)
- Event Type: Birthday, Anniversary, Holiday, or custom type
- Name: The person or event name
- Lines starting with `#` are treated as comments and ignored

**Example File:**
```
Title="Tamil Cinema Legends - Birthday Calendar"

# Birthdays in January
January, 6, Birthday, A. R. Rahman
January, 16, Birthday, Vijay Sethupathi

# Birthdays in February
February, 3, Birthday, Silambarasan (Simbu)

# You can add other types of events
December, 25, Holiday, Christmas
```

---

## 🎨 Color Scheme

Each month has a unique color palette:

| Month | Header Color | Highlight Color | Hex Codes |
|-------|-------------|-----------------|-----------|
| January | Dark Blue | Gold | #2C3E50, #F1C40F |
| February | Purple | Light Purple | #8E44AD, #D2B4DE |
| March | Green | Light Green | #27AE60, #ABEBC6 |
| April | Blue | Light Blue | #2980B9, #AED6F1 |
| May | Orange | Light Orange | #E67E22, #FAD7A0 |
| June | Teal | Light Teal | #16A085, #A3E4D7 |
| July | Red | Light Red | #C0392B, #F2D7D5 |
| August | Dark Blue | Gray | #2C3E50, #D5DBDB |
| September | Dark Orange | Light Orange | #D35400, #F5CBA7 |
| October | Gray | Light Gray | #7F8C8D, #EAEDED |
| November | Dark Blue | Sky Blue | #1F618D, #D6EAF8 |
| December | Dark Green | Light Green | #196F3D, #D4EFDF |

---

## 📊 Output

The generated PDF contains:

1. **Cover Page**
   - Custom calendar title
   - Year and motivational message
   - Decorative design elements

2. **12 Monthly Pages** (one per month)
   - Large, readable month name
   - Color-coded day-of-week headers
   - Calendar grid with all dates
   - Highlighted event cells
   - Event names and types
   - Birthday cake icons (for birthdays)
   - Legend explaining symbols

---

## 🎯 Visual Features

### Calendar Icons
- 🎂 **Cake Icon**: Indicates birthday events
  - Decorative candle with flame
  - Chocolate cake base
  - Pink frosting details
- 📅 **Calendar Icon**: Indicates other event types
- **Colored Backgrounds**: Event days stand out with month-specific colors

### Day-of-Week Colors
Each day of the week has a unique color for quick visual identification:
- **Monday**: Red (#FF6B6B)
- **Tuesday**: Teal (#4ECDC4)
- **Wednesday**: Yellow (#FFE66D)
- **Thursday**: Mint (#95E1D3)
- **Friday**: Pink (#FF8B94)
- **Saturday**: Green (#A8E6CF)
- **Sunday**: Peach (#FFD3B6)

---

## 🔧 Customization

### Change the Output Year

Edit the configuration in the Python file:
```python
YEAR = 2027  # Change to desired year
```

### Modify Color Palettes

Edit the `PALETTES` dictionary in the Python file:
```python
PALETTES = [
    (colors.HexColor("#YOUR_HEADER_COLOR"), colors.HexColor("#YOUR_HIGHLIGHT_COLOR")),
    # ... for each month
]
```

### Adjust Font Sizes

Search for `setFont` calls in the code and modify the font size parameter.

---

## 📦 Dependencies

- **reportlab** (v3.6+): For PDF generation
  - Handles all drawing operations
  - Supports colors, text, and shapes
  - Professional PDF output

Install with:
```bash
pip install reportlab
```

---

## 🐛 Troubleshooting

### Issue: "birthdays.txt not found"
**Solution**: Ensure `birthdays.txt` is in the same directory as the Python script.

### Issue: Calendar title is cut off
**Solution**: The script automatically splits long titles into two lines. If still having issues, shorten the title.

### Issue: Events not appearing
**Possible causes**:
- Check the date format in `birthdays.txt`
- Verify month name spelling (must be full name like "January")
- Ensure the day number is valid (1-31)
- Check for extra spaces in the CSV format

### Issue: Font rendering issues
**Solution**: The script uses standard Helvetica font. Ensure your PDF viewer supports standard fonts.

---

## 💡 Tips & Best Practices

1. **Event Organization**
   - Group events by person in the input file for easy maintenance
   - Use comments (`#`) to organize sections

2. **Naming Conventions**
   - Use clear, readable names
   - Keep names relatively short (15 characters or less)
   - Avoid special characters in names

3. **Calendar Title**
   - Make it descriptive (e.g., "Family Birthdays 2026")
   - Keep it under 50 characters for best display

4. **Printing**
   - Use landscape orientation (already configured)
   - Select "Fit to Page" in your printer settings
   - Use high-quality paper for best results

5. **Sharing**
   - The PDF is ready to share via email or print
   - No additional software needed to view

---

## 📈 Future Enhancements

Potential features for future versions:
- [ ] Support for recurring events
- [ ] Multiple calendar themes
- [ ] Custom font selection
- [ ] Event color customization
- [ ] Export to other formats (PNG, JPG)
- [ ] Web interface for generation
- [ ] Integration with calendar APIs

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📧 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check the troubleshooting section above
- Review example files provided

---

## 🙏 Acknowledgments

- Built with [ReportLab](https://www.reportlab.com/) - The Python PDF Toolkit
- Inspired by the desire to create personalized, beautiful calendars
- Designed with love and creativity for special moments

---

## 📝 Version History

### v2.0 (Current)
- ✨ Enhanced visual design with gradient backgrounds
- 🎂 Added decorative birthday cake icons
- 🎨 Improved color contrast and readability
- 📊 Added visual legend on each month
- 📝 Comprehensive documentation and comments
- 🐛 Fixed blank page issues
- 🎯 Better event type visibility

### v1.0
- Initial release with basic calendar generation
- Event highlighting
- Custom titles

---

## 📞 Contact

**Project Owner**: Personalized Calendar Team  
**Email**: contact@example.com  
**GitHub**: [Your Repository Link](https://github.com/yourusername/PersonalCalendar)

---

**Made with ❤️ for celebrating life's important moments**

*Last Updated: December 2025*
