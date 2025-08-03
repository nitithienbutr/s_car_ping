# pages/📈 stock_detail_page.py
import streamlit as st

st.set_page_config(
    page_title="Stock Detail",
    layout="wide"
)

# Access the query parameters from the URL
query_params = st.query_params

# Get the 'symbol' from the query parameters
stock_symbol = query_params.get("symbol", ["N/A"])[0]

st.title(f"รายละเอียดหุ้น: {stock_symbol}")

if stock_symbol == "N/A":
    st.warning("ไม่พบสัญลักษณ์หุ้นที่ระบุ")
else:
    st.write(f"นี่คือหน้าสำหรับแสดงข้อมูลโดยละเอียดของหุ้น **{stock_symbol}**")
    st.write("คุณสามารถเพิ่มกราฟข้อมูลราคา, ข่าวสาร, หรือรายละเอียดบริษัทเพิ่มเติมได้ที่นี่.")

    # Example of adding more content
    st.subheader("ข้อมูลราคา (จำลอง)")
    st.line_chart({"Price": [10, 12, 11, 13, 14, 13, 15]})

    st.subheader("ข่าวสารล่าสุด (จำลอง)")
    st.write(f"- ข่าว 1 สำหรับ {stock_symbol}")
    st.write(f"- ข่าว 2 สำหรับ {stock_symbol}")

# Add a back button
if st.button("กลับสู่หน้าหลัก"):
    st.switch_page("main_page.py") # Use the filename of your main page