import streamlit as st

st.set_page_config(page_title="Talabat Pro", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #0d0d0d; }
    
    /* الحاوية الرئيسية */
    .main-box {
        background: #1c1c1c;
        padding: 30px;
        border-radius: 20px;
        border: 1px solid #333;
        box-shadow: 0 4px 15px rgba(255, 140, 0, 0.2);
    }

    /* المستطيل العلوي (Header Box) */
    .top-header-box {
        background: #121212;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #ff8c00;
        text-align: center;
        margin-bottom: 25px;
    }
    
    /* تصميم كروت النتائج */
    .result-card {
        background: #262626;
        padding: 15px;
        border-radius: 12px;
        text-align: center;
        border: 1px solid #444;
        margin: 5px;
    }
    .result-value {
        font-size: 20px;
        font-weight: bold;
        color: #ff8c00;
    }
    </style>
""", unsafe_allow_html=True)

# البدء بالحاوية الرئيسية
st.markdown("<div class='main-box'>", unsafe_allow_html=True)

# وضع العنوان داخل المستطيل العلوي مباشرة
st.markdown("<div class='top-header-box'><h2 style='color: #ff8c00; margin: 0;'>🍔 Talabat Pro</h2></div>", unsafe_allow_html=True)

customer_name = st.text_input("Full Name")
order_amount = st.number_input("Order Amount (EGP)", min_value=0.0, step=10.0)

col1, col2 = st.columns(2)
with col1: is_premium = st.radio("Premium?", ["No", "Yes"])
with col2: coupon_available = st.radio("Coupon?", ["No", "Yes"])

if st.button("🚀 Launch Calculation"):
    is_premium_bool = (is_premium == "Yes")
    coupon_bool = (coupon_available == "Yes")
    
    if order_amount >= 1000:
        discount_rate = 0.20 if is_premium_bool else 0.10
    else:
        discount_rate = 0.05 if coupon_bool else 0.0
    
    discount_val = order_amount * discount_rate
    final_price = order_amount - discount_val
    
    st.write("---")
    r1, r2, r3 = st.columns(3)
    
    with r1:
        st.markdown(f"<div class='result-card'>Discount<br><span class='result-value'>{int(discount_rate*100)}%</span></div>", unsafe_allow_html=True)
    with r2:
        st.markdown(f"<div class='result-card'>Value<br><span class='result-value'>{discount_val:.2f}</span></div>", unsafe_allow_html=True)
    with r3:
        st.markdown(f"<div class='result-card'>Final<br><span class='result-value'>{final_price:.2f}</span></div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
