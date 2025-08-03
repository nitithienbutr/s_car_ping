import streamlit as st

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
        background-color: #56DFCF; /* White background */
    }

    /* Set default text color to black for the entire body */
    body {
        color: #000000; /* Black text */
    }

    /* You might need to target specific Streamlit elements if 'body' isn't sufficient */
    /* Example: Make sure st.write/st.text elements are black */
    .st-emotion-cache-1c7v050 { /* This is a common class for st.markdown/st.write output */
        color: #000000;
    }
    /* Or more generally, target common text elements */
    p, div, span, h1, h2, h3, h4, h5, h6, label {
        color: #000000 !important; /* !important to override other styles */
    }

    /* If you also want to change the sidebar background */
    [data-testid="stSidebar"] {
        background-color: #F8F8F8; /* A very light grey for sidebar, or #FFFFFF for pure white */
        color: #000000; /* Ensure sidebar text is black too */
    }

    </style>
    """,
    unsafe_allow_html=True
)

# --- Header Section ---
# You can use columns to arrange elements in the header
col1, col2, col3, col4 = st.columns([1, 4, 1, 1])

with col1:
    st.image("images/sett.png", width=50) # Replace with actual SET logo if available
with col2:
    st.write("") # Placeholder for any other header elements
with col3:
    st.write("") # Placeholder for any other header elements
with col4:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/a/a9/Flag_of_Thailand.svg/255px-Flag_of_Thailand.svg.png", width=30)
    st.write("TH ▼")

st.markdown("---") # Horizontal line for separation

# --- Market Alerts Section (Simple representation) ---
# st.markdown(
#     """
#     <div style="background-color: #ffe0b2; padding: 10px; border-radius: 5px; display: flex; align-items: center;">
#         <span style="color: #ff9800; font-size: 20px; margin-right: 10px;">&#9888;</span>
#         <span style="font-weight: bold;">Market Alerts</span>
#         <span style="margin-left: 20px; color: #757575;">13 มิ.ย. 2568 20:45 <span style="color: #007bff; font-weight: bold;">TIPCO</span> ชี้แจงการซื้อขายหุ้น Big Lot และการเปลี่ยนแปลงโครงสร้างผู้ถือหุ้น (เพิ่มเติม)</span>
#         <span style="margin-left: auto; color: #007bff;">คู่ค้า Market Alert ทั้งหมด &#8594;</span>
#     </div>
#     """,
#     unsafe_allow_html=True
# )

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

# --- Main Content Area (Placeholder) ---
st.markdown("<br>", unsafe_allow_html=True) # Add some space

st.subheader("หุ้นยอดนิยม") # A simple header for the section

# Sample stock data (replace with real data fetching in a production app)
stock_data = [
    {
        "symbol": "AOT",
        "type": "หุ้น",
        "price": 29.75,
        "change_abs": -2.25,
        "change_percent": -7.03,
        "company_th": "บริษัท ท่าอากาศยานไทย จำกัด (มหาชน)"
    },
    {
        "symbol": "CPALL",
        "type": "หุ้น",
        "price": 45.00,
        "change_abs": -1.75,
        "change_percent": -3.74,
        "company_th": "บริษัท ซีพี ออลล์ จำกัด (มหาชน)"
    },
    {
        "symbol": "SCB",
        "type": "หุ้น",
        "price": 118.00,
        "change_abs": -0.50,
        "change_percent": -0.42,
        "company_th": "บริษัท เอสซีบี เอกซ์ จำกัด (มหาชน)"
    },
    {
        "symbol": "PTTEP",
        "type": "หุ้น",
        "price": 113.00,
        "change_abs": 8.00,
        "change_percent": 7.62,
        "company_th": "บริษัท ปตท.สำรวจและผลิตปิโตรเลียม จำกัด (มหาชน)"
    },
    {
        "symbol": "PTT",
        "type": "หุ้น",
        "price": 30.75,
        "change_abs": 0.50,
        "change_percent": 1.65,
        "company_th": "บริษัท ปตท. จำกัด (มหาชน)"
    },
]

# --- Start of Scrollable Container ---
st.markdown('<div class="scrollable-list">', unsafe_allow_html=True)

# Iterate through stock data to create cards
for stock in stock_data:
    change_class = ""
    arrow_icon = ""

    if stock["change_abs"] < 0:
        change_class = "price-down"
        arrow_icon = "&#9660;" # Down arrow (▼)
    elif stock["change_abs"] > 0:
        change_class = "price-up"
        arrow_icon = "&#9650;" # Up arrow (▲)
    else:
        change_class = "price-flat"
        arrow_icon = "&#9679;" # Dot for no change (●)

    # Format numbers for display
    formatted_change_abs = f"{stock['change_abs']:.2f}"
    if stock["change_abs"] > 0:
        formatted_change_abs = f"+{formatted_change_abs}"

    formatted_change_percent = f"({stock['change_percent']:.2f}%)"

    # Construct the URL for the detail page.
    # Ensure the page filename matches exactly, including emoji if present.
    # From your screenshot, the page filename looks like 'stock_detail_page.py' (without emoji).
    # If you renamed it to '📈 stock_detail_page.py', use that here.
    # Based on your previous confirmation, you should have renamed it to '📈 stock_detail_page.py'
    detail_page_url = f"stock_detail_page?symbol={stock['symbol']}" # Assumes '📈 stock_detail_page.py' filename

    st.markdown(
        f"""
        <a href="{detail_page_url}" target="_self" style="text-decoration: none;">
            <div class="stock-card">
                <div class="stock-header">
                    <div class="stock-symbol-group">
                        <span class="star-icon">&#9734;</span> <span class="stock-symbol">{stock['symbol']}</span>
                        <span class="stock-type">{stock['type']}</span>
                    </div>
                    <div class="stock-price {change_class}">
                        {stock['price']:.2f}
                    </div>
                </div>
                <div style="text-align: right;"> <div class="stock-change {change_class}">
                        {arrow_icon} {formatted_change_abs} {formatted_change_percent}
                    </div>
                </div>
                <div class="stock-company-name">
                    {stock['company_th']}
                </div>
            </div>
        </a>
        """,
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True) # --- End of Scrollable Container ---

st.markdown("<br>", unsafe_allow_html=True) # Add some space after the stock list