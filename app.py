import streamlit as st

# Page settings
st.set_page_config(page_title="Best Tech Deals", page_icon="💰", layout="wide")

# Dark Theme CSS
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: white;
    }
    .main {
        background-color: #0e1117;
    }
    .product-card {
        background: #1a1a1a;
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 25px;
        border: 1px solid #333;
        transition: 0.3s;
    }
    .product-card:hover {
        border-color: #ff9900;
        transform: translateY(-5px);
    }
    .product-title {
        font-size: 18px;
        font-weight: bold;
        color: #ffffff;
        margin: 10px 0 5px 0;
    }
    .product-price {
        color: #ff9900;
        font-size: 22px;
        font-weight: bold;
        margin: 5px 0;
    }
    .product-desc {
        color: #aaaaaa;
        font-size: 14px;
        margin: 8px 0;
    }
    .amazon-btn {
        display: inline-block;
        background: #ff9900;
        color: #000000;
        padding: 10px 20px;
        text-decoration: none;
        border-radius: 6px;
        font-weight: bold;
        text-align: center;
        margin-top: 10px;
    }
    .amazon-btn:hover {
        background: #e68a00;
    }
    h1 {
        color: #ffffff !important;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🔥 Best Tech Deals - Amazon Affiliate")

# =====================
# Yahan apne products daalo
# =====================
products = [
    {
        "title": "boAt Smart Watch",
        "price": "₹1,999",
        "image": "https://ibb.co/mrq4MTkN",
        "link": "#",  # Apna Amazon affiliate link yahan daalo
        "desc": "Bluetooth calling, heart rate sensor, 7 days battery"
    },
    {
        "title": "Realme Earbuds",
        "price": "₹999",
        "image": "https://images.unsplash.com/photo-1590658268037-6bf12275a87f?auto=format&fit=crop&w=600&q=80",
        "link": "#",
        "desc": "ANC, 25 hours playtime, deep bass"
    },
    {
        "title": "Mi Power Bank 20000mAh",
        "price": "₹1,499",
        "image": "https://images.unsplash.com/photo-1591063222229-b2e1c34e571e?auto=format&fit=crop&w=600&q=80",
        "link": "#",
        "desc": "Fast charging, dual USB output, Li-Polymer"
    },
    {
        "title": "Noise ColorFit Pro",
        "price": "₹1,799",
        "image": "https://images.unsplash.com/photo-1579586337278-3befd40fd17a?auto=format&fit=crop&w=600&q=80",
        "link": "#",
        "desc": "1.69 inch display, SpO2, 7 days battery"
    },
    {
        "title": "Redmi Earbuds",
        "price": "₹799",
        "image": "https://images.unsplash.com/photo-1583394838336-acd677ed66f1?auto=format&fit=crop&w=600&q=80",
        "link": "#",
        "desc": "Bluetooth 5.2, touch control, IPX4"
    },
    {
        "title": "Samsung 25W Charger",
        "price": "₹1,299",
        "image": "https://images.unsplash.com/photo-1556656793-0270d6e969b7?auto=format&fit=crop&w=600&q=80",
        "link": "#",
        "desc": "Type-C fast charging, original Samsung"
    }
]

# 3 Column Grid
cols = st.columns(3)

for idx, p in enumerate(products):
    with cols[idx % 3]:
        st.markdown(f"""
        <div class="product-card">
            <img src="{p['image']}" style="width:100%; border-radius:10px; margin-bottom:10px;">
            <div class="product-title">{p['title']}</div>
            <div class="product-price">{p['price']}</div>
            <div class="product-desc">{p['desc']}</div>
            <a href="{p['link']}" target="_blank" class="amazon-btn">🛒 Amazon se kharidein</a>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align:center; color:#888;'>Banaya gaya Streamlit se | Amazon Associate</p>", unsafe_allow_html=True)
