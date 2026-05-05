import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO

# পেজ সেটআপ
st.set_page_config(page_title="Product PDF Generator", layout="centered")
st.title("🛒 Product Order List Generator")
st.write("আপনার পণ্যের নাম, দাম এবং পয়েন্ট দিন।")

# সেশন স্টেট (ডেটা জমা রাখার জন্য)
if 'product_list' not in st.session_state:
    st.session_state.product_list = []

# ইনপুট ফর্ম
with st.form("product_form", clear_on_submit=True):
    col1, col2, col3 = st.columns(3)
    name = col1.text_input("পণ্যের নাম")
    price = col2.number_input("আসল দাম", min_value=0.0, step=1.0)
    points = col3.number_input("পয়েন্ট", min_value=0.0, step=1.0)
    
    add_button = st.form_submit_button("তালিকায় যোগ করুন")

if add_button and name:
    # হিসাব: (Price - 90% of points)
    buying_price = price - (points * 0.90)
    st.session_state.product_list.append({
        "name": name, "price": price, "points": points, "buying_price": buying_price
    })
    st.success(f"{name} যোগ হয়েছে!")

# তালিকা দেখানো
if st.session_state.product_list:
    st.subheader("আপনার তালিকা")
    st.table(st.session_state.product_list)
    
    if st.button("তালিকা ক্লিয়ার করুন"):
        st.session_state.product_list = []
        st.rerun()

    # PDF তৈরির ফাংশন
    def create_pdf(data):
        buffer = BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        width, height = A4
        
        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(width / 2, height - 50, "Product Order List")
        
        y = height - 100
        c.setFont("Helvetica-Bold", 12)
        c.drawString(60, y, "Product Name")
        c.drawString(220, y, "Price")
        c.drawString(350, y, "Points")
        c.drawString(460, y, "Buying Price")
        
        c.setFont("Helvetica", 10)
        for p in data:
            y -= 20
            c.drawString(60, y, p['name'])
            c.drawString(220, y, f"{p['price']:.2f}")
            c.drawString(350, y, f"{p['points']:.2f}")
            c.drawString(460, y, f"{p['buying_price']:.2f}")
        
        c.save()
        buffer.seek(0)
        return buffer

    # ডাউনলোড বাটন
    pdf_file = create_pdf(st.session_state.product_list)
    st.download_button(
        label="📥 PDF ডাউনলোড করুন",
        data=pdf_file,
        file_name="Order_List.pdf",
        mime="application/pdf"
    )
