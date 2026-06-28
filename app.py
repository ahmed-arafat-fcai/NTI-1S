import streamlit as st

st.set_page_config(page_title="Talabat Pro", layout="centered")

st.markdown("""
    <style>
    /* 1. خلفية الموقع كاملة */
    .stApp { background-color: #0d0d0d; }
    
    /* 2. الحاوية الأساسية مع حواف متوهجة برتقالية */
    .main-box {
        background: linear-gradient(145deg, #1a1a1a, #0d0d0d);
        padding: 40px;
        border-radius: 25px;
        border: 2px solid transparent;
        background-clip: padding-box;
        box-shadow: 0 0 20px rgba(255, 140, 0, 0.3); /* توهج برتقالي */
        position: relative;
    }
    .main-box::before {
        content: '';
        position: absolute;
        top: -2px; bottom: -2px; left: -2px; right: -2px;
        background: linear-gradient(45deg, #ff8c00, #ff4500);
        border-radius: 26px;
        z-index: -1;
    }

    /* 3. تنسيق الهيدر داخل المستطيل */
    .header-box {
        background-color: #262626;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 30px;
    }
    h1 { color: #ff8c00 !important; margin: 0 !important; }

    /* 4. تنسيق الزر */
    div.stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #ff8c00, #e67e00);
        color: white;
        border: none;
        padding: 15px;
        border-radius: 12px;
        font-weight: bold;
        font-size: 16px;
    }
    </style>
""", unsafe_allow_html=True)

# تطبيق الهيكلة
st.markdown("<div class='main-box'>", unsafe_allow_html=True)

# الهيدر المدمج
st.markdown("<div class='header-box'><h1>🍔 Talabat Pro</h1></div>", unsafe_allow_html=True)

customer_name = st.text_input("Full Name / Company Name", placeholder="e.g. Ahmed")
order_amount = st.number_input("Order Amount (EGP)", min_value=0.0, step=10.0)

col1, col2 = st.columns(2)
with col1:
    is_premium = st.radio("Premium Member?", ["No", "Yes"])
with col2:
    coupon_available = st.radio("Coupon Available?", ["No", "Yes"])

if st.button("🚀 Launch Calculation"):
    # المنطق البرمجي (صحيح ومجرب)
    is_premium_bool = (is_premium == "Yes")
    coupon_bool = (coupon_available == "Yes")
    
    if order_amount >= 1000:
        discount_rate = 0.20 if is_premium_bool else 0.10
    else:
        discount_rate = 0.05 if coupon_bool else 0.0
    
    discount_val = order_amount * discount_rate
    final_price = order_amount - discount_val
    
    st.write("---")
    c1, c2, c3 = st.columns(3)
    c1.metric("Discount", f"{int(discount_rate*100)}%")
    c2.metric("Value", f"{discount_val:.2f}")
    c3.metric("Final", f"{final_price:.2f}")

st.markdown("</div>", unsafe_allow_html=True)
