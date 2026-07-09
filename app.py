import streamlit as st

# Cấu hình trang
st.set_page_config(page_title="Gold Trading Dashboard", layout="wide")

st.title("📊 Bảng Phân Tích Kỹ Thuật Vàng")

# Dữ liệu mẫu
st.subheader("Chi tiết chiến lược: Giao dịch trong ngày")

col1, col2 = st.columns([1, 2])

with col1:
    st.info("**Khuyến nghị: MUA**")
    st.write("Vùng giá vào: **> 4094**")
    st.write("Mục tiêu 1: **4164**")
    st.write("Mục tiêu 2: **4180**")
    st.warning("Điểm dừng lỗ / Vô hiệu: **4094**")

with col2:
    st.subheader("Biểu đồ kỹ thuật")
    st.components.v1.html("""
    <div class="tradingview-widget-container">
      <div id="tradingview_12345"></div>
      <script type="text/javascript" src="https://s3.tradingview.com/tv.js"></script>
      <script type="text/javascript">
      new TradingView.widget(
      {
      "width": "100%",
      "height": 400,
      "symbol": "OANDA:XAUUSD",
      "interval": "30",
      "timezone": "Etc/UTC",
      "theme": "light",
      "style": "1",
      "locale": "en",
      "toolbar_bg": "#f1f3f6",
      "enable_publishing": false,
      "container_id": "tradingview_12345"
      }
      );
      </script>
    </div>
    """, height=420)

st.divider()
st.subheader("Bảng dữ liệu mức giá")
data = {
    "Mức giá": [4202, 4180, 4164, 4127, 4094, 4055, 4021],
    "Độ quan trọng": ["**", "**", "**", "N/A", "***", "**", "**"]
}
st.table(data)
