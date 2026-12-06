import streamlit as st
from products import products

# Page config
st.set_page_config(
    page_title="My Affiliate Store",
    page_icon="🛍️",
    layout="wide"
)

# 🌙 Custom Dark Theme CSS
st.markdown("""
<style>
/* Main background */
.stApp {
    background-color: #0f172a;
    color: #e2e8f0;
}

/* Sidebar dark */
section[data-testid="stSidebar"] {
    background-color: #1e293b !important;
}

/* Headings */
h1, h2, h3 {
    color: #f8fafc !important;
}

/* Product card styling */
.product-card {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 24px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    transition: all 0.3s ease;
}
.product-card:hover {
    transform: translateY(-5px);
    border-color: #6366f1;
    box-shadow: 0 8px 24px rgba(99, 102, 241, 0.3);
}

/* Image */
.product-img {
    width: 100%;
    height: 200px;
    object-fit: cover;
    border-radius: 12px;
    margin-bottom: 12px;
    border: 1px solid #334155;
}

/* Text */
.product-category {
    font-size: 12px;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: 700;
    margin-bottom: 6px;
}

.product-title {
    font-size: 17px;
    font-weight: 600;
    color: #f8fafc;
    margin: 6px 0;
    line-height: 1.4;
}

.product-price {
    font-size: 18px;
    color: #22c55e;
    font-weight: 800;
    margin: 6px 0;
}

.product-desc {
    font-size: 13px;
    color: #cbd5e1;
    margin: 8px 0;
    line-height: 1.5;
}

/* Buy button */
.buy-btn {
    display: inline-block;
    background: linear-gradient(135deg, #6366f1, #4f46e5);
    color: white;
    padding: 10px 18px;
    border-radius: 10px;
    text-decoration: none;
    font-weight: 700;
    font-size: 14px;
    margin-top: 10px;
    transition: all 0.2s;
    border: none;
    cursor: pointer;
    text-align: center;
}
.buy-btn:hover {
    background: linear-gradient(135deg, #4f46e5, #4338ca);
    transform: scale(1.02);
}

/* Search input */
.stTextInput > div > div > input {
    background-color: #1e293b;
    color: #f8fafc;
    border: 1px solid #475569;
}
.stTextInput > div > div > input:focus {
    border-color: #6366f1;
}

/* Footer */
.footer {
    text-align: center;
    padding: 20px;
    color: #64748b;
    font-size: 13px;
    border-top: 1px solid #334155;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🛍️ My Affiliate Store")
st.markdown("<p style='color:#94a3b8;'>Best trending products | Amazon Associate Links</p>", unsafe_allow_html=True)

# Search box
search = st.text_input("🔍 Search products...", placeholder="e.g. earbuds, watch, bulb")

# Filter products
if search:
    filtered = [p for p in products if search.lower() in p["title"].lower()]
else:
    filtered = products

# Show in grid (3 columns)
cols = st.columns(3)
for idx, p in enumerate(filtered):
    with cols[idx % 3]:
        st.markdown(f"""
        <div class="product-card">
            <img src="{p['image']}" class="product-img" alt="{p['title']}">
            <div class="product-category">{p['category']}</div>
            <div class="product-title">{p['title']}</div>
            <div class="product-price">{p['price']}</div>
            <div class="product-desc">{p['description']}</div>
            <a href="{p['affiliate_link']}" target="_blank" class="buy-btn">🛒 Buy on Amazon</a>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    Made with ❤️ using Streamlit • Amazon Affiliate Store
</div>
""", unsafe_allow_html=True)
