import streamlit as st
from st_supabase_connection import SupabaseConnection

# --- Page Configuration (Optional but good practice) ---
st.set_page_config(
    page_title="SET-like Page",
    layout="wide",  # Use wide layout for more space
    initial_sidebar_state="collapsed" # Start with sidebar collapsed if any
)

# --- Custom CSS for background and text color ---
st.markdown(
    """
    <style>
    /* Target the main app view container for background */
    [data-testid="stAppViewContainer"] {
        background-color: #FFFFFF; /* Changed to white for consistency with card background */
    }

    /* Set default text color to black for the entire body */
    body {
        color: #000000; /* Black text */
    }

    /* You might need to target specific Streamlit elements if 'body' isn't sufficient */
    /* Or more generally, target common text elements */
    p, div, span, h1, h2, h3, h4, h5, h6, label {
        color: #000000 !important; /* !important to override other styles */
    }
    
    /* If you also want to change the sidebar background */
    [data-testid="stSidebar"] {
        background-color: #F8F8F8; /* A very light grey for sidebar, or #FFFFFF for pure white */
        color: #000000; /* Ensure sidebar text is black too */
    }

    /* --- Custom CSS for Stock Cards: These styles define the card appearance --- */
    .stock-card {
        background-color: #FFFFFF; /* White background for each individual card */
        border-radius: 8px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1); /* Subtle shadow around each card */
        padding: 15px 20px;
        margin-bottom: 12px; /* Space between individual cards */
        display: flex; /* Use flexbox for layout inside the card */
        flex-direction: column; /* Stack items vertically within the card */
        width: 100%; /* Make card take full width of its container column */
        cursor: pointer; /* Indicate it's clickable */
        transition: transform 0.1s ease-in-out; /* Smooth hover effect */
        text-decoration: none; /* Remove underline from the link */
        color: inherit; /* Inherit text color from parent to apply black text inside card */
    }

    .stock-card:hover {
        transform: translateY(-3px); /* Lift effect on hover */
        box-shadow: 0 4px 8px rgba(0,0,0,0.15); /* Slightly stronger shadow on hover */
    }

    .stock-header {
        display: flex; /* Use flexbox for elements in the header line (symbol group & price) */
        justify-content: space-between; /* Pushes symbol group to left, price to right */
        align-items: center;
        margin-bottom: 5px;
    }

    .stock-symbol-group {
        display: flex;
        align-items: center;
        gap: 8px; /* Space between star, symbol, and 'หุ้น' */
    }

    .stock-symbol {
        font-size: 1.2em; /* Larger font for symbol (e.g., AOT) */
        font-weight: bold;
    }

    .stock-type {
        color: #888; /* Gray for 'หุ้น' text */
        font-size: 0.9em;
    }

    .stock-price {
        font-size: 1.4em; /* Larger font for the price number */
        font-weight: bold;
        text-align: right; /* Align price to the right */
    }

    .stock-change {
        font-size: 1em;
        font-weight: bold;
        text-align: right; /* Align change details to the right */
        display: flex;
        align-items: center;
        justify-content: flex-end; /* Align arrow and change percentage to the right */
        gap: 5px; /* Space between arrow and change percentage */
    }

    .stock-company-name {
        font-size: 0.9em;
        color: #555; /* Slightly darker gray for company full name */
    }

    /* Colors for price changes */
    .price-down {
        color: #E74C3C; /* Red for negative change */
    }
    .price-up {
        color: #2ECC71; /* Green for positive change */
    }
    .price-flat {
        color: #3498DB; /* Blue for no change (or neutral color) */
    }

    /* Star icon styling */
    .star-icon {
        color: #FFD700; /* Gold color for filled star if desired, or black for outline */
        font-size: 1.2em;
    }
    
    /* --- Main Stock List Scrollable Container CSS --- */
    .scrollable-list {
        max-height: 500px; /* Set a maximum height for the list of cards */
        overflow-y: auto; /* Enable vertical scrolling if content exceeds max-height */
        padding-right: 15px; /* Add padding to prevent content from hiding under scrollbar */
        /* Optional: style the scrollbar for better aesthetics */
        scrollbar-width: thin; /* Firefox */
        scrollbar-color: #888 #f1f1f1; /* Firefox (thumb track) */
    }
    /* Webkit (Chrome, Safari) scrollbar styles */
    .scrollable-list::-webkit-scrollbar {
        width: 10px;
    }
    .scrollable-list::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 5px;
    }
    .scrollable-list::-webkit-scrollbar-thumb {
        background: #888;
        border-radius: 5px;
    }
    .scrollable-list::-webkit-scrollbar-thumb:hover {
        background: #555;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- Supabase Connection ---
# Use st.connection to create a cached connection to Supabase.
# This will automatically read credentials from .streamlit/secrets.toml

# Temporary code for debugging (remove after fixing secrets.toml)
# Replace with your actual URL and key
SUPABASE_URL = "https://abcdefg.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6IndpdmN2bXBveXltdnBsbGNsemZhIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTExNjgyNzAsImV4cCI6MjA2Njc0NDI3MH0.wSThuxgIBdgw5d0VvFvs4Yp3ZttYM-JgG5kwJbu73TQ"

try:
    # Pass the URL and Key directly as kwargs
    conn = st.connection("supabase", type=SupabaseConnection, url=SUPABASE_URL, key=SUPABASE_KEY)
except Exception as e:
    st.error(f"Error connecting to Supabase. Error: {e}")
    st.stop()
# try:
#     conn = st.connection("supabase", type=SupabaseConnection)
# except Exception as e:
#     st.error(f"Error connecting to Supabase. Please check your `.streamlit/secrets.toml` file. Error: {e}")
#     st.stop() # Stop the app execution if connection fails

# --- Fetch Data from Supabase ---
@st.cache_data(ttl=600)  # Cache the data for 10 minutes (600 seconds)
def fetch_stock_data():
    """Fetches stock data from the 'stocks' table in Supabase."""
    try:
        # Use a simple select query to get all data from the 'stocks' table
        # .execute() returns a tuple (data, count). We want the data.
        rows, count = conn.table("stocks").select("*").execute()
        return rows[0]  # The fetched data is in the first element of the tuple
    except Exception as e:
        st.error(f"Failed to fetch data from Supabase. Make sure your table 'stocks' exists and has data. Error: {e}")
        return []

# Fetch the data from the database
stock_data = fetch_stock_data()

# --- Header Section ---
# You can use columns to arrange elements in the header
col1, col2, col3, col4 = st.columns([1, 4, 1, 1])

with col1:
    st.image("images/sett.png", width=50) # Replace with actual SET logo if available
with col2:
    # Adjusted to match the layout of the original image
    st.markdown(
        """
        <div style="display: flex; align-items: center; justify-content: space-between; font-size: 14px; padding: 5px 0;">
            <div>SET</div>
            <div style="background-color: #eee; padding: 2px 8px; border-radius: 5px; font-weight: bold;">Closed</div>
            <div style="font-weight: bold;">1,122.70</div>
            <div style="color: red;">-5.92 (-0.52%)</div>
            <div>มูลค่า (ล้านบาท) <span style="font-weight: bold;">42,301.91</span></div>
            <div>ปริมาณ ('000 หุ้น) <span style="font-weight: bold;">8,428,637</span></div>
            <div>ข้อมูลล่าสุด 14 มิ.ย. 2568 03:20:02</div>
        </div>
        """,
        unsafe_allow_html=True
    )
with col3:
    st.write("") # Placeholder for any other header elements
with col4:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/a/a9/Flag_of_Thailand.svg/255px-Flag_of_Thailand.svg.png", width=30)
    st.write("TH ▼")

st.markdown("---") # Horizontal line for separation

# --- Market Alerts Section (Simple representation) ---
st.markdown(
    """
    <div style="background-color: #ffe0b2; padding: 10px; border-radius: 5px; display: flex; align-items: center;">
        <span style="color: #ff9800; font-size: 20px; margin-right: 10px;">&#9888;</span>
        <span style="font-weight: bold;">Market Alerts</span>
        <span style="margin-left: 20px; color: #757575;">13 มิ.ย. 2568 20:45 <span style="color: #007bff; font-weight: bold;">TIPCO</span> ชี้แจงการซื้อขายหุ้น Big Lot และการเปลี่ยนแปลงโครงสร้างผู้ถือหุ้น (เพิ่มเติม)</span>
        <span style="margin-left: auto; color: #007bff;">คู่ค้า Market Alert ทั้งหมด &#8594;</span>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True) # Add some space

# --- Main Search and Login/Factsheet Section ---
col_logo, col_search, col_links, col_member = st.columns([1, 4, 1, 1])

with col_logo:
    st.image("images/sett.png", width=80) # SET logo
with col_search:
    search_query = st.text_input("ค้นหาหลักทรัพย์, ข่าว, เนื้อหา", "", help="พิมพ์คำค้นหาของคุณ")
    # You might want to add a search button if needed, but the image implies a direct search icon
    # if st.button("ค้นหา"):
    #     st.write(f"คุณค้นหา: {search_query}")
with col_links:
    st.markdown(
        """
        <div style="text-align: right;">
            <p style="margin-bottom: 5px; font-size: 14px;">ค้นหาข้อมูล</p>
            <p style="font-size: 14px;">/ Factsheet</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    # You could add icons here using st.image or custom HTML/CSS
with col_member:
    st.markdown(
        """
        <div style="background-color: #ffc107; padding: 15px; border-radius: 5px; text-align: center; color: white; font-weight: bold;">
            <span style="font-size: 24px;">&#128274;</span><br>
            SET Member
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True) # Add some space

# --- Navigation Bar ---
nav_options = ["ข้อมูลการซื้อขาย", "ผู้ถือหลักทรัพย์", "กฎเกณฑ์และกำกับ", "บริการ", "ความรู้และวิธี", "เกี่ยวกับ ตลท."]
cols_nav = st.columns(len(nav_options))

for i, option in enumerate(nav_options):
    with cols_nav[i]:
        st.markdown(
            f"""
            <div style="text-align: center; padding: 10px 0; border-bottom: 2px solid transparent; font-weight: bold; cursor: pointer;">
                {option}
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("---") # Horizontal line for separation

# --- Main Content Area - Stock List ---
st.markdown("<br>", unsafe_allow_html=True) # Add some space
st.subheader("หุ้นยอดนิยม") # A simple header for the section

# --- Start of Scrollable Container ---
st.markdown('<div class="scrollable-list">', unsafe_allow_html=True)

# Iterate through stock data (now fetched from Supabase) to create cards
if stock_data: # Only render if data is not empty
    for stock in stock_data:
        change_class = ""
        arrow_icon = ""
        
        # We need to handle the possibility of change_abs being None or 0
        if stock.get("change_abs", 0) < 0:
            change_class = "price-down"
            arrow_icon = "&#9660;" # Down arrow (▼)
        elif stock.get("change_abs", 0) > 0:
            change_class = "price-up"
            arrow_icon = "&#9650;" # Up arrow (▲)
        else:
            change_class = "price-flat"
            arrow_icon = "&#9679;" # Dot for no change (●)

        # Format numbers for display, handling None values from the database
        price = stock.get("price", 0.0)
        formatted_change_abs = f"{stock.get('change_abs', 0.0):.2f}"
        if stock.get('change_abs', 0) > 0:
            formatted_change_abs = f"+{formatted_change_abs}"
        
        formatted_change_percent = f"({stock.get('change_percent', 0.0):.2f}%)"

        # Construct the URL for the detail page.
        # Ensure the page filename matches exactly.
        detail_page_url = f"stock_detail_page?symbol={stock['symbol']}"

        st.markdown(
            f"""
            <a href="{detail_page_url}" target="_self" style="text-decoration: none;">
                <div class="stock-card">
                    <div class="stock-header">
                        <div class="stock-symbol-group">
                            <span class="star-icon">&#9734;</span>
                            <span class="stock-symbol">{stock.get('symbol', 'N/A')}</span>
                            <span class="stock-type">{stock.get('type', 'N/A')}</span>
                        </div>
                        <div class="stock-price {change_class}">
                            {price:.2f}
                        </div>
                    </div>
                    <div style="text-align: right;">
                        <div class="stock-change {change_class}">
                            {arrow_icon} {formatted_change_abs} {formatted_change_percent}
                        </div>
                    </div>
                    <div class="stock-company-name">
                        {stock.get('company_th', 'N/A')}
                    </div>
                </div>
            </a>
            """,
            unsafe_allow_html=True
        )
else:
    st.info("No stock data found in the database. Please check your Supabase table and connection.")


st.markdown('</div>', unsafe_allow_html=True) # --- End of Scrollable Container ---

st.markdown("<br>", unsafe_allow_html=True) # Add some space after the stock list