import streamlit as st

st.set_page_config(
    page_title="My Affiliate Store",
    page_icon="🛍️",
    layout="wide"
)

# ==================== PRODUCTS LIST (Yahan apna link daalo) ====================
products = [
    {
        "title": "Rechargeable LED Book Reading Light with Timer Display, Acrylic Lamp | 3 Color Temperature Modes, Adjustable Brightness, Portable Eye Protection Light, For Reading in Bed, Home, Office & Study",
        "category": "Electronics",
        "price": "₹900",
        "description": "NIGHT READING LIGHT WITH BEST BATTERY BACKUP.",
        "image": "https://m.media-amazon.com/images/I/51Mz3L9vG5L._SX300_.jpg",
        "affiliate_link": "https://amazon.in/dp/B0XXXXXXX?tag=YOURTAG-21"
    },
    {
        "title": "Noise Colorfit Pro 5 Smart Watch",
        "category": "Watches",
        "price": "₹1,999",
        "description": "AMOLED Display, Bluetooth Calling, 7 Days Battery.",
        "image": "https://m.media-amazon.com/images/I/61yQ0pX8qDL._SX300_.jpg",
        "affiliate_link": "https://amazon.in/dp/B0XXXXXXX?tag=YOURTAG-21"
    },
    {
        "title": "Philips LED Bulb 9W (Pack of 2)",
        "category": "Home & Kitchen",
        "price": "₹249",
        "description": "Bright White Light, Energy Saving, Long Life.",
        "image": "https://m.media-amazon.com/images/I/41+ZXv8XvqL._SX300_.jpg",
        "affiliate_link": "https://amazon.in/dp/B0XXXXXXX?tag=YOURTAG-21"
    },
    {
        "title": "SanDisk 128GB Pen Drive",
        "category": "Electronics",
        "price": "₹449",
        "description": "USB 3.0, High Speed, Reliable Storage.",
        "image": "https://m.media-amazon.com/images/I/31YyX+R1qLL._SX300_.jpg",
        "affiliate_link": "https://amazon.in/dp/B0XXXXXXX?tag=YOURTAG-21"
    },
    {
        "title": "boAt Rockerz 255 Sports Neckband",
        "category": "Electronics",
        "price": "₹999",
        "description": "10MM Drivers, IPX5 Waterproof, 30H Playback.",
        "image": "https://m.media-amazon.com/images/I/41n+8B3LhVL._SX300_.jpg",
        "affiliate_link": "https://amazon.in/dp/B0XXXXXXX?tag=YOURTAG-21"
    },
    {
        "title": "Amazon Basics AAA Batteries (Pack of 4)",
        "category": "Home & Kitchen",
        "price": "₹149",
        "description": "Long Lasting Power, Leak Resistant.",
        "image": "https://m.media-amazon.com/images/I/41jX1YKL7IL._SX300_.jpg",
        "affiliate_link": "https://amazon.in/dp/B0XXXXXXX?tag=YOURTAG-21"
    },
    {
        "title": "Realme Buds Air 6 TWS Earbuds",
        "category": "Electronics",
        "price": "₹1,799",
        "description": "Active Noise Cancellation, 30H Battery.",
        "image": "https://m.media-amazon.com/images/I/51YK+2QvS9L._SX300_.jpg",
        "affiliate_link": "https://amazon.in/dp/B0XXXXXXX?tag=YOURTAG-21"
    },
    {
        "title": "Wipro LED Tube Light 20W",
        "category": "Home & Kitchen",
        "price": "₹399",
        "description": "Cool Day Light, Energy Efficient.",
        "image": "https://m.media-amazon.com/images/I/41x+97sL3HL._SX300_.jpg",
        "affiliate_link": "https://amazon.in/dp/B0XXXXXXX?tag=YOURTAG-21"
    },
    {
        "title": "Fire-Boltt Ninja Call Smart Watch",
        "category": "Watches",
        "price": "₹1,499",
        "description": "1.83" Display, Bluetooth Calling, IP68.",
        "image": "https://m.media-amazon.com/images/I/51KGCYF4AqL._SX300_.jpg",
        "affiliate_link": "https://amazon.in/dp/B0XXXXXXX?tag=YOURTAG-21"
    },
    {
        "title": "Ambrane 20000mAh Power Bank",
        "category": "Electronics",
        "price": "₹1,099",
        "description": "22.5W Fast Charging, Dual Output.",
        "image": "https://m.media-amazon.com/images/I/51ZY+G1kGEL._SX300_.jpg",
        "affiliate_link": "https://amazon.in/dp/B0XXXXXXX?tag=YOURTAG-21"
    },
]

# ==================== DARK THEME CSS ====================
st.markdown("""
<style>
.stApp { background-color: #0f172a; color: #e2e8f0; }
section[data-testid="stSidebar"] { background-color: #1e293b !important; }
h1, h2, h3 { color: #f8fafc !important; }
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
    box-shadow: 0 8px 24px rgba(99,102,241,0.3);
}
.product-img { width: 100%; height: 200px; object-fit: cover; border-radius: 12px; margin-bottom: 12px; border: 1px solid #334155; }
.product-category { font-size: 12px; color: #94a3b8; text-transform: uppercase; letter-spacing: 1px; font-weight: 700; margin-bottom: 6px; }
.product-title { font-size: 17px; font-weight: 600; color: #f8fafc; margin: 6px 0; line-height: 1.4; }
.product-price { font-size: 18px; color: #22c55e; font-weight: 800; margin: 6px 0; }
.product-desc { font-size: 13px; color: #cbd5e1; margin: 8px 0; line-height: 1.5; }
.buy-btn {
    display: inline-block;
    background: linear-gradient(135deg, #6366f1, #4f46e5);
    color: white; padding: 10px 18px; border-radius: 10px;
    text-decoration: none; font-weight: 700; font-size: 14px;
    margin-top: 10px; border: none; cursor: pointer; text-align: center;
}
.buy-btn:hover { background: linear-gradient(135deg, #4f46e5, #4338ca); transform: scale(1.02); }
.stTextInput > div > div > input {
    background-color: #1e293b; color: #f8fafc; border: 1px solid #475569;
}
.footer { text-align: center; padding: 20px; color: #64748b; font-size: 13px; border-top: 1px solid #334155; margin-top: 40px; }
</style>
""", unsafe_allow_html=True)

# ==================== UI ====================
st.title("🛍️ My Affiliate Store")
st.markdown("<p style='color:#94a3b8;'>Best trending products | Amazon Associate Links</p>", unsafe_allow_html=True)

search = st.text_input("🔍 Search products...", placeholder="e.g. earbuds, watch, bulb")

if search:
    filtered = [p for p in products if search.lower() in p["title"].lower() or search.lower() in p["category"].lower()]
else:
    filtered = products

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

st.markdown("""
<div class="footer">
    Made with ❤️ using Streamlit • Amazon Affiliate Store
</div>
""", unsafe_allow_html=True)
 streamlit as st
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
