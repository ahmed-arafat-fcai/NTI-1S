import streamlit as st

# إعداد الصفحة لتكون بوضعية واسعة
st.set_page_config(page_title="Talabat Pro", layout="centered")

# CSS المخصص (هنا السر في جعل الموقع "جاهز للبيع")
st.markdown("""
    <style>
    /* تغيير لون الخلفية للأسود الفخم */
    .stApp {
        background-color: #0e1117;
    }
    /* تنسيق الكارديو (Container) */
    .main-box {
        background-color: #1c2128;
        padding: 40px;
        border-radius: 20px;
        border: 1px solid #30363d;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }
    /* تنسيق النصوص */
    h1, label, p { color: #ffffff !important; }
    
    /* تنسيق زر الحساب */
    div.stButton > button {
        width: 100%;
        background-color: #7231ea; /* لون بنفسجي عصري */
        color: white;
        font-weight: bold;
        border: none;
        padding: 12px;
        border-radius: 10px;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background-color: #5a26b8;
    }
    /* تنسيق المدخلات */
    .stTextInput > div > div > input, .stNumberInput > div > div > input {
        background-color: #0e1117 !important;
        color: white !important;
        border: 1px solid #30363d !important;
    }
    </style>
""", unsafe_allow_html=True)

# الواجهة داخل الحاوية
st.markdown("<div class='main-box'>", unsafe_allow_html=True)
st.title("🍔 Talabat Pro")
st.write("Calculate your order discount professionally.")

customer_name = st.text_input("Full Name / Company Name", placeholder="e.g. Ahmed")
order_amount = st.number_input("Order Amount (EGP)", min_value=0.0, step=10.0)

col1, col2 = st.columns(2)
with col1:
    is_premium = st.radio("Premium Member?", ["No", "Yes"])
with col2:
    coupon_available = st.radio("Coupon Available?", ["No", "Yes"])

if st.button("🚀 Launch Calculation"):
    # المنطق البرمجي (تم التأكد منه)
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
