import streamlit as st

def main():
    st.set_page_config(page_title="ระบบคำนวณค่าบริการงานติดตั้งอุปกรณ์", layout="wide")
    
    st.title("คิดค่าบริการงานติดตั้งอุปกรณ์ ธุรกิจเสริม")
    st.divider()

    # --- ส่วนที่ 1: ค่าแรงพนักงาน ---
    st.header("1. ค่าแรงพนักงาน")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        wage_per_hr = st.number_input("ราคา/ชม (พชง.6)", value=164.19, step=0.01)
    with col2:
        hours = st.number_input("จำนวนชั่วโมงปฏิบัติงาน", value=1, min_value=1)
    with col3:
        staff_count = st.number_input("จำนวนผู้ปฏิบัติงาน", value=1, min_value=1)
    
    total_wage = wage_per_hr * hours * staff_count
    st.info(f"รวมค่าแรงพนักงาน: {total_wage:,.2f} บาท")

    # --- ส่วนที่ 2: ค่าปลดสับ ---
    st.header("2. ค่าปลดสับ")
    switch_cost = st.number_input("ราคาต่อครั้ง (ค่าปลดสับ)", value=570.0, step=10.0)
    switch_qty = st.number_input("จำนวนครั้ง", value=1, min_value=0)
    
    total_switch = switch_cost * switch_qty
    st.info(f"รวมค่าปลดสับ: {total_switch:,.2f} บาท")

    # --- ส่วนที่ 3: รายการอุปกรณ์ ---
    st.header("3. รายการอุปกรณ์")
    
    # กำหนดรายการอุปกรณ์เริ่มต้น
    items = [
        {"name": "Bird Spikes", "price": 325.0, "qty": 3},
        {"name": "LIGHTNING ARRESTER COVERS", "price": 110.0, "qty": 3},
        {"name": "DROPOUT FUSE CUTOUT COVERS", "price": 670.0, "qty": 3},
        {"name": "TRANSFORMER BUSHING COVERS", "price": 294.0, "qty": 3},
    ]

    total_items_cost = 0
    
    # สร้างตารางกรอกข้อมูลอุปกรณ์
    cols = st.columns([4, 2, 2, 2])
    cols[0].write("**รายการ**")
    cols[1].write("**ราคา/หน่วย**")
    cols[2].write("**จำนวน**")
    cols[3].write("**รวม**")

    updated_items = []
    for item in items:
        col_n, col_p, col_q, col_t = st.columns([4, 2, 2, 2])
        name = col_n.text_input("ชื่อรายการ", value=item["name"], label_visibility="collapsed", key=f"n_{item['name']}")
        price = col_p.number_input("ราคา", value=item["price"], label_visibility="collapsed", key=f"p_{item['name']}")
        qty = col_q.number_input("จำนวน", value=item["qty"], min_value=0, label_visibility="collapsed", key=f"q_{item['name']}")
        
        row_total = price * qty
        col_t.write(f"{row_total:,.2f}")
        
        total_items_cost += row_total

    st.divider()

    # --- ส่วนสรุปผลการคำนวณ ---
    grand_total = total_wage + total_switch + total_items_cost
    
    st.subheader("สรุปราคาเสนอผู้ใช้ไฟ")
    
    c1, c2 = st.columns(2)
    with c1:
        st.write(f"ค่าแรงรวม:")
        st.write(f"ค่าปลดสับรวม:")
        st.write(f"ค่าอุปกรณ์รวม:")
        st.markdown("### **ราคาสุทธิเสนอผู้ใช้ไฟ:**")
    
    with c2:
        st.write(f"{total_wage:,.2f} บาท")
        st.write(f"{total_switch:,.2f} บาท")
        st.write(f"{total_items_cost:,.2f} บาท")
        st.markdown(f"### **{grand_total:,.2f} บาท**")

if __name__ == "__main__":
    main()