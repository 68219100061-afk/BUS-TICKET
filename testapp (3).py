import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="BUS TICKET BOOKING",
    page_icon="🎟️"
)

#กำหนดราคาตั๋ว
prices = {
    "ลพบุรี-กรุงเทพฯ":100,
    "ลพบุรี-สิงห์บุรี":50,
    "ลพบุรี-สระบุรี":60
}

#แสดงหัวข้อเว็บไซต์
st.title("🎟️BUS TICKET BOOKING")
st.write("ระบบจองตั๋วรถโดยสารออนไลน์")

st.divider()

#แสดงเส้นทางรถโดยสาร
st.subheader("เส้นทางรถโดยสาร")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("ลพบุรี-กรุงเทพฯ")
  st.write("120 บาท")

with col2:
  st.info("ลพบุรี-สิงห์บุรี")
  st.write("50 บาท")

with col3:
  st.info("ลพบุรี-สระบุรี")
  st.write("60 บาท")

st.divider()

#แบบฟอร์มจองตั๋ว
st.subheader("แบบฟอร์มจองต๋ว")
name = st.text_input("ชื่อผู้โดยสาร")
ticket = st.selectbox(
    "เลือกเส้นทาง",
    ["ลพบุรี-กรุงเทพฯ","ลพบุรี-สิงห์บุรี","ลพบุรี-สระบุรี"]
)
quantity = st.number_input(
    "จำนวนตั๋ว",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อตั๋ว: ",price,"บาท")
st.write("จำนวน: ",quantity,"ใบ")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันการจอง
if st.button("ยืนยันการจองตั๋ว"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้โดยสาร")
  else:
    st.success("สั่งซื้อตั๋วเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้โดนสาร:",name)
    st.write("ประเภทตั๋ว:",ticket)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่อตั๋ว:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("BUS TICKET BOOKING")
