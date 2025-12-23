"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    PERSONALIZED CALENDAR GENERATOR                          ║
║                                                                              ║
║  A feature-rich Python application that generates beautiful, customized      ║
║  PDF calendars with event management, color-coded styling, and visual       ║
║  enhancements.                                                              ║
║                                                                              ║
║  Author: Personalized Calendar Project                                      ║
║  Version: 2.0                                                               ║
║  License: MIT                                                               ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import calendar
import os
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import inch
from datetime import datetime

# ============================================================================
# CONFIGURATION SECTION
# ============================================================================
# Update these settings to customize your calendar generation

INPUT_FILE = "birthdays.txt"  # Path to the events data file
YEAR = 2026                    # The year for which to generate the calendar
OUTPUT_FILENAME = f"Friends_Calendar_{YEAR}.pdf"  # Name of the output PDF file

# ============================================================================
# COLOR PALETTES
# ============================================================================
# Each month has a unique color pair: (Header Color, Event Highlight Color)
# These colors are carefully selected to ensure good readability and visual appeal
# Format: (Header_Color_Hex, Highlight_Color_Hex)

PALETTES = [
    (colors.HexColor("#2C3E50"), colors.HexColor("#F1C40F")), # January - Dark Blue & Gold
    (colors.HexColor("#8E44AD"), colors.HexColor("#D2B4DE")), # February - Purple & Light Purple
    (colors.HexColor("#27AE60"), colors.HexColor("#ABEBC6")), # March - Green & Light Green
    (colors.HexColor("#2980B9"), colors.HexColor("#AED6F1")), # April - Blue & Light Blue
    (colors.HexColor("#E67E22"), colors.HexColor("#FAD7A0")), # May - Orange & Light Orange
    (colors.HexColor("#16A085"), colors.HexColor("#A3E4D7")), # June - Teal & Light Teal
    (colors.HexColor("#C0392B"), colors.HexColor("#F2D7D5")), # July - Red & Light Red
    (colors.HexColor("#2C3E50"), colors.HexColor("#D5DBDB")), # August - Dark Blue & Gray
    (colors.HexColor("#D35400"), colors.HexColor("#F5CBA7")), # September - Dark Orange & Light Orange
    (colors.HexColor("#7F8C8D"), colors.HexColor("#EAEDED")), # October - Gray & Light Gray
    (colors.HexColor("#1F618D"), colors.HexColor("#D6EAF8")), # November - Dark Blue & Sky Blue
    (colors.HexColor("#196F3D"), colors.HexColor("#D4EFDF")), # December - Dark Green & Light Green
]


# ============================================================================
# FILE PARSING FUNCTION
# ============================================================================

def load_events_from_file(filepath):
    """
    Parse events from a text file and extract calendar title.
    
    This function reads a custom text file containing event information and
    organizes them by month for easy access during PDF generation.
    
    File Format Expected:
    - Title="Your Calendar Title" (optional, first line)
    - Month, Day, Event Type, Name
    - Example: "March, 15, Birthday, John Doe"
    - Lines starting with # are treated as comments and ignored
    
    Args:
        filepath (str): Path to the input text file containing events
        
    Returns:
        tuple: (events_by_month dict, calendar_title str)
            - events_by_month: Dictionary with months (1-12) as keys,
                             containing {day: [list of events]} mappings
            - calendar_title: The title extracted from the file, or default if not found
            
    Raises:
        File not found errors are caught and reported gracefully
        Invalid lines are skipped with error message
    """
    # Initialize dictionary with all 12 months
    events_by_month = {m: {} for m in range(1, 13)}
    calendar_title = "Personal Calendar 2026"  # Default title if none provided
    
    if not os.path.exists(filepath):
        print(f"Error: {filepath} not found. Please create it!")
        return events_by_month, calendar_title

    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            # Skip empty lines and comments
            if not line or line.startswith("#"):
                continue
            
            # Extract calendar title if present
            if line.startswith("Title="):
                # Remove various formatting attempts and extract the title
                calendar_title = line.replace('Title="', '').replace('Title=', '').replace('"', '')
                continue
            
            try:
                # Parse event line: Month, Day, Type, Name
                parts = [p.strip() for p in line.split(',')]
                month_str = parts[0]
                day = int(parts[1])
                e_type = parts[2]
                name = parts[3]
                
                # Convert month name (e.g., "March") to month number (3)
                month_num = datetime.strptime(month_str, "%B").month
                
                # Create list for this day if it doesn't exist yet
                if day not in events_by_month[month_num]:
                    events_by_month[month_num][day] = []
                
                # Add the event to the day
                events_by_month[month_num][day].append(f"{e_type}: {name}")
                
            except Exception as e:
                # Report parsing errors but continue processing
                print(f"Skipping invalid line: {line} ({e})")
    
    return events_by_month, calendar_title


# ============================================================================
# PDF GENERATION FUNCTION
# ============================================================================

def generate_pdf():
    """
    Generate a comprehensive, beautifully styled PDF calendar with events.
    
    This function creates a multi-page landscape PDF calendar with:
    - Custom title cover page with decorative elements
    - 12 monthly pages with color-coded styling
    - Event highlighting with visual indicators
    - Decorative birthday cake icons for birthday events
    - Interactive legend explaining the visual indicators
    
    The calendar uses:
    - Month-specific color palettes for visual variety
    - Color-coded day-of-week headers
    - Decorative elements (circles, lines) for visual appeal
    - High contrast text for readability
    - Professional typography and spacing
    
    Files Used:
    - Input: birthdays.txt (from load_events_from_file)
    - Output: PDF file (name from OUTPUT_FILENAME constant)
    
    Returns:
        None (creates PDF file as side effect)
    """
    # Load all events and calendar title from the input file
    events_data, calendar_title = load_events_from_file(INPUT_FILE)
    
    # Initialize PDF canvas in landscape mode for better month viewing
    c = canvas.Canvas(OUTPUT_FILENAME, pagesize=landscape(letter))
    width, height = landscape(letter)

    # ========================================================================
    # COVER PAGE GENERATION
    # ========================================================================
    
    # Create gradient background with multiple colored layers
    gradient_colors = ["#0F1419", "#1a1f2e", "#2a3f5f", "#1a1f2e"]
    for i in range(len(gradient_colors) - 1):
        c.setFillColor(colors.HexColor(gradient_colors[i]))
        c.rect(0, height - (i * height / len(gradient_colors)), 
               width, height / len(gradient_colors), fill=1, stroke=0)
    
    # Add decorative colorful circles of various sizes for visual interest
    decorative_circles = [
        (50, height - 50, 30, "#FF6B6B"),           # Bottom-left red
        (width - 50, height - 50, 30, "#4ECDC4"),   # Bottom-right teal
        (50, 50, 25, "#FFE66D"),                     # Top-left yellow
        (width - 50, 50, 25, "#95E1D3"),             # Top-right mint
        (width/2, height * 0.75, 20, "#FF8B94"),     # Center pink
        (width/4, height/4, 15, "#A8E6CF"),          # Left-center green
        (3*width/4, height/4, 15, "#FFD3B6"),        # Right-center peach
    ]
    
    for x, y, size, color in decorative_circles:
        c.setFillColor(colors.HexColor(color))
        c.circle(x, y, size, fill=1, stroke=0)
    
    # Display the calendar title with smart line-breaking for long titles
    c.setFillColor(colors.HexColor("#FFFFFF"))
    title_words = calendar_title.split()
    
    if len(title_words) > 3:
        # Split long titles into two lines for better readability
        mid = len(title_words) // 2
        title_line1 = " ".join(title_words[:mid])
        title_line2 = " ".join(title_words[mid:])
        c.setFont("Helvetica-Bold", 42)
        c.drawCentredString(width/2, height/2 + 100, title_line1)
        c.drawCentredString(width/2, height/2 + 45, title_line2)
    else:
        # Single line title for shorter titles
        c.setFont("Helvetica-Bold", 50)
        c.drawCentredString(width/2, height/2 + 70, calendar_title)
    
    # Add decorative separator lines with gradient effect
    c.setStrokeColor(colors.HexColor("#FF6B6B"))
    c.setLineWidth(4)
    c.line(width/2 - 200, height/2 + 25, width/2 + 200, height/2 + 25)
    
    c.setStrokeColor(colors.HexColor("#4ECDC4"))
    c.setLineWidth(2)
    c.line(width/2 - 180, height/2 + 15, width/2 + 180, height/2 + 15)
    
    # Add subtitle with celebratory message
    c.setFont("Helvetica", 22)
    c.setFillColor(colors.HexColor("#B0E0E6"))
    c.drawCentredString(width/2, height/2 - 30, f"✦ {YEAR} • A Year of Celebrations ✦")
    
    # Add inspirational footer text
    c.setFont("Helvetica-Bold", 14)
    c.setFillColor(colors.HexColor("#FFE66D"))
    c.drawCentredString(width/2, 130, "★ Personalized Calendar ★")
    
    c.setFont("Helvetica-Oblique", 12)
    c.setFillColor(colors.HexColor("#B0E0E6"))
    c.drawCentredString(width/2, 100, "Designed with love and creativity")
    c.drawCentredString(width/2, 75, "Celebrate every moment, remember every person")
    
    c.showPage()

    # ========================================================================
    # MONTHLY CALENDAR PAGES GENERATION
    # ========================================================================
    
    for m_num in range(1, 13):
        # Get colors for this month
        header_color, highlight_color = PALETTES[m_num-1]
        m_name = calendar.month_name[m_num]
        
        # === BACKGROUND AND HEADER ===
        
        # Light background for the entire month page
        c.setFillColor(colors.HexColor("#F8F9FA"))
        c.rect(0, 0, width, height, fill=1, stroke=0)
        
        # Colored header area for month display
        c.setFillColor(header_color)
        c.rect(0, height - 100, width, 100, fill=1, stroke=0)
        
        # Strong white separator line between header and calendar
        c.setStrokeColor(colors.white)
        c.setLineWidth(4)
        c.line(0, height - 100, width, height - 100)

        # === MONTH TITLE AND YEAR ===
        
        # Large month name in white for high contrast
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 60)
        c.drawCentredString(width/2, height - 45, m_name)
        
        # Year display below month name
        c.setFont("Helvetica-Bold", 22)
        c.setFillColor(colors.white)
        c.drawCentredString(width/2, height - 80, str(YEAR))
        
        # Decorative line under header
        c.setStrokeColor(colors.white)
        c.setLineWidth(2)
        c.line(width/2 - 300, height - 105, width/2 + 300, height - 105)

        # === CALENDAR GRID SETUP ===
        
        # Get calendar data for this month
        cal = calendar.monthcalendar(YEAR, m_num)
        
        # Set grid dimensions and positioning
        grid_w, grid_h = 10.2 * inch, 4.2 * inch
        x_start, y_start = (width - grid_w) / 2, 100
        col_w = grid_w / 7  # Width of each column (7 days)
        row_h = grid_h / len(cal)  # Height of each row

        # === DAY-OF-WEEK HEADERS ===
        
        # Unique color for each day of the week
        day_colors = [
            colors.HexColor("#FF6B6B"),  # Monday - Red
            colors.HexColor("#4ECDC4"),  # Tuesday - Teal
            colors.HexColor("#FFE66D"),  # Wednesday - Yellow
            colors.HexColor("#95E1D3"),  # Thursday - Mint
            colors.HexColor("#FF8B94"),  # Friday - Pink
            colors.HexColor("#A8E6CF"),  # Saturday - Green
            colors.HexColor("#FFD3B6"),  # Sunday - Peach
        ]
        
        # Draw day-of-week header cells
        for i, day in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
            # Draw colored background for day header
            c.setFillColor(day_colors[i])
            c.rect(x_start + (i * col_w), y_start + grid_h + 5, col_w, 28, fill=1, stroke=0)
            
            # Draw white day name text
            c.setFillColor(colors.white)
            c.setFont("Helvetica-Bold", 13)
            c.drawCentredString(x_start + (i * col_w) + col_w/2, y_start + grid_h + 14, day)

        # === DRAW CALENDAR CELLS ===
        
        for r_idx, week in enumerate(cal):
            for c_idx, day in enumerate(week):
                # Calculate cell position
                x = x_start + (c_idx * col_w)
                y = y_start + grid_h - ((r_idx + 1) * row_h)
                
                # Skip empty cells (days from other months)
                if day == 0:
                    continue
                
                # Check if this day has any events
                has_event = day in events_data[m_num]
                
                # === CELL BACKGROUND ===
                
                if has_event:
                    # Event cells: colored background with bold border
                    c.setFillColor(highlight_color)
                    c.rect(x + 1, y + 1, col_w - 2, row_h - 2, fill=1, stroke=0)
                    
                    # Strong border to highlight event cells
                    c.setStrokeColor(header_color)
                    c.setLineWidth(3)
                    c.rect(x + 1, y + 1, col_w - 2, row_h - 2, fill=0, stroke=1)
                else:
                    # Regular cells: white background with light border
                    c.setFillColor(colors.white)
                    c.rect(x + 1, y + 1, col_w - 2, row_h - 2, fill=1, stroke=0)
                    c.setStrokeColor(colors.HexColor("#D0D0D0"))
                    c.setLineWidth(1.5)
                    c.rect(x + 1, y + 1, col_w - 2, row_h - 2, fill=0, stroke=1)
                
                # === DAY NUMBER ===
                
                c.setFillColor(header_color)
                c.setFont("Helvetica-Bold", 18)
                c.drawString(x + 6, y + row_h - 20, str(day))
                
                # === EVENT DETAILS AND DECORATIONS ===
                
                if has_event:
                    # Check if any event is a birthday for decorative cake icon
                    has_birthday = False
                    for event in events_data[m_num][day]:
                        if "Birthday" in event:
                            has_birthday = True
                            break
                    
                    # Draw decorative birthday cake icon if birthday event exists
                    if has_birthday:
                        cake_x = x + col_w - 12
                        cake_y = y + row_h - 10
                        
                        # Draw candle flame (gold with red highlight)
                        c.setFillColor(colors.HexColor("#FFD700"))
                        c.circle(cake_x, cake_y, 2, fill=1, stroke=0)
                        c.setFillColor(colors.HexColor("#FF6347"))
                        c.circle(cake_x, cake_y + 1, 1.5, fill=1, stroke=0)
                        
                        # Draw cake base (brown rectangle)
                        c.setFillColor(colors.HexColor("#8B4513"))
                        c.rect(cake_x - 3, cake_y - 6, 6, 5, fill=1, stroke=0)
                        
                        # Draw frosting decorations (pink circles)
                        c.setFillColor(colors.HexColor("#FF69B4"))
                        c.circle(cake_x - 2, cake_y - 5, 0.8, fill=1, stroke=0)
                        c.circle(cake_x, cake_y - 5, 0.8, fill=1, stroke=0)
                        c.circle(cake_x + 2, cake_y - 5, 0.8, fill=1, stroke=0)
                    
                    # === EVENT TEXT ===
                    
                    c.setFont("Helvetica-Bold", 8.5)
                    c.setFillColor(colors.HexColor("#1a1a1a"))
                    
                    # Display up to 2 events per day
                    for idx, event in enumerate(events_data[m_num][day][:2]):
                        # Parse event: "Type: Name"
                        event_parts = event.split(': ')
                        event_type = event_parts[0] if len(event_parts) > 0 else "Event"
                        display_name = event_parts[1] if len(event_parts) > 1 else "Unknown"
                        
                        # Truncate long names to fit cell
                        if len(display_name) > 12:
                            display_name = display_name[:9] + "..."
                        
                        # Choose icon based on event type
                        event_indicator = "🎂 " if "Birthday" in event_type else "📅 "
                        event_text = f"{event_indicator}{event_type.upper()}"
                        name_text = display_name
                        
                        # Calculate vertical position for this event
                        y_offset = y + row_h - 31 - (idx * 13)
                        
                        # Draw event type with icon
                        c.drawString(x + 4, y_offset, event_text)
                        
                        # Draw person's name in smaller font below type
                        c.setFont("Helvetica", 7.5)
                        c.drawString(x + 4, y_offset - 8, name_text)
                        
                        # Reset font for next iteration
                        c.setFont("Helvetica-Bold", 8.5)

        # === LEGEND / FOOTER ===
        
        # Add visual legend explaining symbols and colors
        legend_y = 30
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(header_color)
        c.drawString(50, legend_y, "Legend:")
        
        # Legend entries
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.HexColor("#333333"))
        c.drawString(50, legend_y - 16, "🎂 = Birthday Event")
        c.drawString(width/3, legend_y - 16, "📅 = Other Events")
        c.drawString(2*width/3 - 80, legend_y - 16, "Colored Background = Event Day")

        c.showPage()

    # ========================================================================
    # SAVE AND COMPLETE
    # ========================================================================
    
    # Save the PDF file
    c.save()
    print(f"✓ Success! '{OUTPUT_FILENAME}' has been created.")



# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    """
    Main execution block.
    
    This script generates a personalized PDF calendar when run directly.
    Example usage:
        python "Personalised Calendar.py"
    
    The script will:
    1. Read events from birthdays.txt
    2. Generate a beautifully formatted PDF calendar
    3. Save the calendar as Friends_Calendar_2026.pdf (or specified year)
    """
    try:
        generate_pdf()
    except Exception as e:
        print(f"✗ Error generating calendar: {e}")
        print("Please ensure birthdays.txt is in the same directory and properly formatted.")
