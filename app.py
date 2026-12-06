# app.py
import streamlit as st
from products import PRODUCTS

st.set_page_config(
    page_title="My Amazon Store",
    page_icon="🛒",
    layout="wide"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
.main {
    padding-top: 2rem;
}
.product-card {
    border: 1px solid #e0e0e0;
    border-radius: 14px;
    padding: 18px;
    background: #ffffff;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    transition: all 0.2s ease;
    height: 100%;
    display: flex;
    flex-direction: column;
}
.product-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 6px 16px rgba(0,0,0,0.12);
    border-color: #ff9900;
}
.product-image {
    width: 100%;
    height: 220px;
    object-fit: cover;
    border-radius: 10px;
    margin-bottom: 12px;
    background: #f5f5f5;
}
.product-cat {
    font-size: 11px;
    font-weight: 700;
    color: #ff9900;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 6px;
}
.product-title {
    font-size: 16px;
    font-weight: 700;
    color: #111;
    margin: 4px 0;
    line-height: 1.3;
}
.product-price {
    font-size: 18px;
    font-weight: 800;
    color: #b12704;
    margin: 8px 0;
}
.product-desc {
    font-size: 13px;
    color: #555;
    margin: 8px 0 14px 0;
    flex-grow: 1;
}
.buy-btn {
    display: inline-block;
    background: #ff9900;
    color: #111 !important;
    padding: 10px 16px;
    border-radius: 8px;
    text-decoration: none;
    font-weight: 700;
    text-align: center;
    border: none;
    cursor: pointer;
    width: 100%;
}
.buy-btn:hover {
    background: #e88900;
    color: #111 !important;
}
.disclaimer {
    font-size: 12px;
    color: #666;
    margin-top: 40px;
    padding-top: 20px;
    border-top: 1px solid #eee;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.title("🛒 My Amazon Associate Store")
st.caption("Best deals with genuine Amazon affiliate links")
st.markdown("---")

# ---------- Sidebar Filters ----------
st.sidebar.header("🔍 Filter Karo")
categories = sorted(list(set(p["category"] for p in PRODUCTS)))
selected_cat = st.sidebar.selectbox("Category", ["All"] + categories)
search_query = st.sidebar.text_input("Search product name...")

# ---------- Filter Products ----------
filtered = PRODUCTS

if selected_cat != "All":
    filtered = [p for p in filtered if p["category"] == selected_cat]

if search_query:
    q = search_query.lower()
    filtered = [
        p for p in filtered
        if q in p["title"].lower() or q in p.get("description", "").lower()
    ]

st.subheader(f"📦 {len(filtered)} Products Dikh Rihe Hain")

# ---------- Product Grid ----------
cols = st.columns(3)
for idx, product in enumerate(filtered):
    with cols[idx % 3]:
        st.markdown(f"""
        <div class="product-card">
            <img src="{product.get('image', 'https://via.placeholder.com/400x220?text=No+Image')}" 
                 class="product-image" alt="{product['title']}">
            <div class="product-cat">{product['category']}</div>
            <div class="product-title">{product['title']}</div>
            <div class="product-price">{product['price']}</div>
            <div class="product-desc">{product.get('description', '')}</div>
            <a href="{product['affiliate_link']}" target="_blank" class="buy-btn">Buy on Amazon →</a>
        </div>
        """, unsafe_allow_html=True)

# ---------- Footer Disclaimer ----------
st.markdown("""
<div class="disclaimer">
<b>Amazon Associate Disclosure:</b> Main ek Amazon Associate hoon aur main qualifying purchases se commission kamata hoon. 
Product ki price aur availability badal sakti hai. "Buy on Amazon" par click karne se aap Amazon.in par mere affiliate link ke raaste jaoge.
</div>
""", unsafe_allow_html=True)
