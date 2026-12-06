import streamlit as st

# Page config
st.set_page_config(
    page_title="TechDeals Live | Amazon Affiliate",
    page_icon="⚡",
    layout="wide"
)

# ==================== PREMIUM EDM NEON CSS ====================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@500;700&display=swap');

:root {
    --bg: #050505;
    --card: #0a0a0f;
    --neon-cyan: #00f2ff;
    --neon-purple: #bc13fe;
    --neon-red: #ff0055;
    --text: #ffffff;
    --muted: #888888;
}

.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: 'Rajdhani', sans-serif;
}

/* Animated Background Grid */
.bg-grid {
    position: fixed;
    top: 0; left: 0; width: 100%; height: 100%;
    background-image: 
        linear-gradient(rgba(0, 242, 255, 0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 242, 255, 0.03) 1px, transparent 1px);
    background-size: 40px 40px;
    z-index: -1;
    pointer-events: none;
}

/* Header */
.edm-header {
    background: linear-gradient(135deg, #0a0a0f, #1a0a33);
    border: 2px solid var(--neon-cyan);
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 20px;
    box-shadow: 0 0 30px rgba(0, 242, 255, 0.2);
    position: relative;
    overflow: hidden;
}
.edm-header::before {
    content: "";
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: conic-gradient(from 0deg, transparent, var(--neon-purple), var(--neon-cyan), transparent);
    animation: rotate 10s linear infinite;
    z-index: 0;
    opacity: 0.3;
}
.edm-header h1 {
    color: var(--text);
    margin: 0;
    font-size: 42px;
    font-family: 'Orbitron', sans-serif;
    text-transform: uppercase;
    letter-spacing: 2px;
    text-shadow: 0 0 15px var(--neon-cyan);
    position: relative;
    z-index: 1;
}
.edm-header p {
    color: var(--neon-cyan);
    margin: 8px 0 0;
    font-size: 18px;
    font-weight: 700;
    position: relative;
    z-index: 1;
}

/* Marquee Ticker */
.marquee {
    background: #000;
    border: 1px solid var(--neon-purple);
    border-radius: 10px;
    padding: 10px 20px;
    margin-bottom: 20px;
    overflow: hidden;
    white-space: nowrap;
    box-shadow: 0 0 15px rgba(188, 19, 254, 0.3);
}
.marquee-content {
    display: inline-block;
    animation: marquee 20s linear infinite;
    color: var(--neon-cyan);
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 16px;
    text-shadow: 0 0 8px var(--neon-cyan);
}
@keyframes marquee {
    0% { transform: translateX(100%); }
    100% { transform: translateX(-100%); }
}

/* Live Deals Banner */
.live-banner {
    background: linear-gradient(90deg, #1a0033, #001a33);
    border: 2px solid var(--neon-red);
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 25px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 0 25px rgba(255, 0, 85, 0.4);
}
.live-badge {
    display: inline-block;
    background: var(--neon-red);
    color: white;
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 14px;
    text-transform: uppercase;
    letter-spacing: 1px;
    padding: 6px 16px;
    border-radius: 30px;
    animation: blink 1s infinite;
    box-shadow: 0 0 15px var(--neon-red);
    margin-bottom: 12px;
    display: inline-block;
}
@keyframes blink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
}

/* Countdown Timer */
.countdown {
    display: flex;
    gap: 15px;
    margin-top: 10px;
}
.countdown-box {
    background: #000;
    border: 1px solid var(--neon-cyan);
    border-radius: 10px;
    padding: 8px 12px;
    text-align: center;
    min-width: 70px;
}
.countdown-box .num {
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 24px;
    color: var(--neon-cyan);
    text-shadow: 0 0 10px var(--neon-cyan);
    display: block;
}
.countdown-box .label {
    font-size: 10px;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* Search Section */
.search-section {
    background: var(--card);
    border: 1px solid #1a1a2e;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 25px;
    box-shadow: 0 0 20px rgba(0, 242, 255, 0.1);
}

/* Product Card - EDM Style */
.product-card {
    background: var(--card);
    border: 1px solid #1a1a2e;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 20px;
    transition: all 0.3s ease;
    display: flex;
    flex-direction: column;
    height: 100%;
    position: relative;
    overflow: hidden;
}
.product-card:hover {
    transform: translateY(-8px);
    border-color: var(--neon-cyan);
    box-shadow: 0 0 30px rgba(0, 242, 255, 0.2);
}
.product-card.live-deal {
    border-color: var(--neon-red);
    box-shadow: 0 0 25px rgba(255, 0, 85, 0.2);
}
.product-card.live-deal:hover {
    border-color: var(--neon-red);
    box-shadow: 0 0 40px rgba(255, 0, 85, 0.4);
}

/* Image with Fallback */
.product-image {
    width: 100%;
    height: 190px;
    object-fit: cover;
    border-radius: 12px;
    margin-bottom: 12px;
    background: #000;
    border: 1px solid #222;
    display: block;
}

/* Placeholder style for broken images */
.img-placeholder {
    width: 100%;
    height: 190px;
    background: linear-gradient(135deg, #1a1a2e, #0f0f1a);
    border-radius: 12px;
    border: 1px solid #333;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #555;
    font-size: 12px;
    font-weight: 700;
    text-align: center;
    margin-bottom: 12px;
}

.category-badge {
    display: inline-block;
    font-size: 10px;
    font-weight: 900;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: var(--neon-purple);
    background: rgba(188, 19, 254, 0.1);
    border: 1px solid rgba(188, 19, 254, 0.3);
    padding: 3px 10px;
    border-radius: 100px;
    margin-bottom: 8px;
    font-family: 'Orbitron', sans-serif;
}

.live-tag {
    position: absolute;
    top: 12px;
    right: 12px;
    background: var(--neon-red);
    color: white;
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 11px;
    padding: 4px 10px;
    border-radius: 6px;
    animation: blink 1s infinite;
    z-index: 10;
    box-shadow: 0 0 10px var(--neon-red);
}

.title {
    font-size: 16px;
    font-weight: 800;
    color: var(--text);
    margin: 4px 0;
    line-height: 1.35;
    font-family: 'Rajdhani', sans-serif;
}

.price {
    font-size: 22px;
    font-weight: 900;
    color: var(--neon-cyan);
    margin: 6px 0;
    text-shadow: 0 0 10px var(--neon-cyan);
    font-family: 'Orbitron', sans-serif;
}

.desc {
    font-size: 13px;
    color: var(--muted);
    margin: 6px 0;
    line-height: 1.4;
}

/* Buttons */
.stButton > button, .stLinkButton > a {
    background: linear-gradient(45deg, var(--neon-cyan), var(--neon-purple)) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 10px 16px !important;
    font-weight: 800 !important;
    width: 100% !important;
    margin-top: 10px !important;
    text-align: center !important;
    text-decoration: none !important;
    display: block !important;
    font-family: 'Rajdhani', sans-serif;
    box-shadow: 0 0 15px rgba(0, 242, 255, 0.4);
    transition: all 0.3s ease !important;
}
.stButton > button:hover, .stLinkButton > a:hover {
    background: linear-gradient(45deg, var(--neon-purple), var(--neon-cyan)) !important;
    box-shadow: 0 0 25px rgba(188, 19, 254, 0.6) !important;
    transform: scale(1.02) !important;
}

/* Disclaimer */
.disclaimer {
    margin-top: 50px;
    padding: 20px;
    background: var(--card);
    border: 1px solid #1a1a2e;
    border-radius: 12px;
    color: var(--muted);
    font-size: 12px;
    line-height: 1.5;
    text-align: center;
}
</style>
<div class="bg-grid"></div>
""", unsafe_allow_html=True)

# ==================== HEADER ====================
st.markdown("""
<div class="edm-header">
    <h1>⚡ TECHDEALS LIVE</h1>
    <p>Amazon Affiliate • Neon EDM Style • Real Deals</p>
</div>
""", unsafe_allow_html=True)

# ==================== MARQUEE TICKER ====================
st.markdown("""
<div class="marquee">
    <div class="marquee-content">
        🔥 LIVE DEALS UPDATE: Smart Watches up to 60% OFF • Headphones Flash Sale • Limited Stock • Grab Before Expires • Amazon Affiliate Links Inside • New Deals Every Hour
    </div>
</div>
""", unsafe_allow_html=True)

# ==================== LIVE DEALS BANNER + COUNTDOWN ====================
st.markdown("""
<div class="live-banner">
    <div class="live-badge">🔥 LIVE DEAL ACTIVE</div>
    <div style="color: white; font-family: 'Orbitron', sans-serif; font-size: 20px; font-weight: 900; margin-bottom: 10px;">
        Deal Expires In:
    </div>
    <div class="countdown">
        <div class="countdown-box"><span class="num" id="days">00</span><span class="label">Days</span></div>
        <div class="countdown-box"><span class="num" id="hours">04</span><span class="label">Hours</span></div>
        <div class="countdown-box"><span class="num" id="mins">23</span><span class="label">Mins</span></div>
        <div class="countdown-box"><span class="num" id="secs">15</span><span class="label">Secs</span></div>
    </div>
</div>
""", unsafe_allow_html=True)

st.components.v1.html("""
<script>
const countDownDate = new Date().getTime() + (5 * 60 * 60 * 1000);
const x = setInterval(function() {
    const now = new Date().getTime();
    const distance = countDownDate - now;
    const days = Math.floor(distance / (1000 * 60 * 60 * 24));
    const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
    const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
    const seconds = Math.floor((distance % (1000 * 60)) / 1000);
    document.getElementById("days").innerHTML = days.toString().padStart(2, '0');
    document.getElementById("hours").innerHTML = hours.toString().padStart(2, '0');
    document.getElementById("mins").innerHTML = minutes.toString().padStart(2, '0');
    document.getElementById("secs").innerHTML = seconds.toString().padStart(2, '0');
    if (distance < 0) {
        clearInterval(x);
        document.getElementById("days").innerHTML = "00";
        document.getElementById("hours").innerHTML = "00";
        document.getElementById("mins").innerHTML = "00";
        document.getElementById("secs").innerHTML = "00";
    }
}, 1000);
</script>
""", height=0)

# ==================== SEARCH & CATEGORY ====================
st.markdown('<div class="search-section">', unsafe_allow_html=True)
col_search, col_cat = st.columns([3, 1])
with col_search:
    search_query = st.text_input("🔍 Search products...", placeholder="Type product name...", key="search_input")
with col_cat:
    category_filter = st.selectbox("Category", ["All", "Smart Watches", "Headphones", "Accessories"], key="cat_select")
st.markdown('</div>', unsafe_allow_html=True)

# ==================== PRODUCT DATA ====================
# NOTE: Apne GitHub se images ka link yahan daalo (Niche tareeka padho)
products = [
    {
        "title": "boAt Smart Watch X",
        "price": "₹1,999",
        "category": "Smart Watches",
        "desc": "Bluetooth calling, heart rate sensor, 7 days battery, 1.69 inch AMOLED display",
        "image": "https://images.unsplash.com/photo-1579586337278-3befd40fd17a?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": True
    },
    {
        "title": "Realme Buds Air 5",
        "price": "₹999",
        "category": "Headphones",
        "desc": "ANC, 25 hours playtime, deep bass, Bluetooth 5.3, gaming mode",
        "image": "https://images.unsplash.com/photo-1590857734018-951e90459f4d?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": True
    },
    {
        "title": "Mi Power Bank 20000mAh",
        "price": "₹1,499",
        "category": "Accessories",
        "desc": "Fast charging, dual USB output, Li-Polymer battery, slim pocket design",
        "image": "https://images.unsplash.com/photo-1604734670896-9e86d8875e2e?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": False
    },
    {
        "title": "Noise ColorFit Pro 5",
        "price": "₹1,799",
        "category": "Smart Watches",
        "desc": "1.69 inch display, SpO2, 7 days battery, IP68 water resistant, 100+ sports modes",
        "image": "https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": True
    },
    {
        "title": "Redmi Earbuds S",
        "price": "₹799",
        "category": "Headphones",
        "desc": "Bluetooth 5.2, touch control, IPX4 water resistant, 20 hours playtime with case",
        "image": "https://images.unsplash.com/photo-1583394838336-acd977476f09?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": False
    },
    {
        "title": "Samsung 25W Charger",
        "price": "₹1,299",
        "category": "Accessories",
        "desc": "Type-C fast charging, original Samsung adapter, compatible with all devices",
        "image": "https://images.unsplash.com/photo-1586750790170-d256856bf830?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": False
    },
    {
        "title": "OnePlus Nord Buds 2",
        "price": "₹2,299",
        "category": "Headphones",
        "desc": "12.4mm drivers, 30 hours playtime, quick charge, IP55 rated, deep bass",
        "image": "https://images.unsplash.com/photo-1606220500447-2b860703ee1b?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": True
    },
    {
        "title": "Samsung Galaxy Watch 6",
        "price": "₹5,999",
        "category": "Smart Watches",
        "desc": "Health monitoring, sleep tracking, AMOLED display, 5ATM water resistant",
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": False
    },
    {
        "title": "HP Laptop Backpack",
        "price": "₹1,799",
        "category": "Accessories",
        "desc": "Water resistant, 15.6 inch laptop compartment, anti-theft pocket, comfortable straps",
        "image": "https://images.unsplash.com/photo-1553062347-43f396949755?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": False
    },
    {
        "title": "JBL Go 3 Speaker",
        "price": "₹2,499",
        "category": "Headphones",
        "desc": "Portable Bluetooth speaker, IP67 waterproof, 5 hours playtime, bold design",
        "image": "https://images.unsplash.com/photo-1608043152267-03ba7767cae3?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": True
    },
    {
        "title": "iPhone 15 Clear Case",
        "price": "₹499",
        "category": "Accessories",
        "desc": "Shockproof, clear back, precise cutouts, wireless charging compatible",
        "image": "https://images.unsplash.com/photo-1556656792-851d45d1a053?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": False
    },
    {
        "title": "boAt Rockerz 255",
        "price": "₹1,199",
        "category": "Headphones",
        "desc": "Neckband earphones, 20 hours playtime, ASAP charge, IPX7 water resistant",
        "image": "https://images.unsplash.com/photo-1588978334833-e08528a09c55?w=600&h=500&fit=crop",
        "link": "#",
        "is_live": False
    }
]

# ==================== FILTERING ====================
filtered = []
for p in products:
    match_cat = (category_filter == "All") or (p["category"] == category_filter)
    match_search = (search_query == "") or (search_query.lower() in p["title"].lower()) or (search_query.lower() in p["desc"].lower())
    if match_cat and match_search:
        filtered.append(p)

st.write(f"**🔥 Showing {len(filtered)} results**")

# ==================== IMAGE RENDER HELPER ====================
def render_image(image_url):
    """Image render karega agar broken hoga toh placeholder dikhayega"""
    return f"""
    <img src="{image_url}" 
         class="product-image" 
         onerror="this.style.display='none'; this.parentElement.querySelector('.img-placeholder').style.display='flex';"
         alt="Product">
    <div class="img-placeholder" style="display:none;">
        ❌ Image Not Available
    </div>
    """

# ==================== LIVE DEALS GRID (Top) ====================
live_products = [p for p in filtered if p["is_live"]]
if live_products:
    st.markdown("""
    <div style="margin-bottom: 20px;">
        <h3 style="color: var(--neon-red); font-family: 'Orbitron', sans-serif; text-transform: uppercase; letter-spacing: 1px; text-shadow: 0 0 10px var(--neon-red);">
            ⚡ LIVE DEALS ONLY
        </h3>
    </div>
    """, unsafe_allow_html=True)
    cols = st.columns(min(3, len(live_products)))
    for idx, p in enumerate(live_products):
        with cols[idx % len(cols)]:
            st.markdown(f"""
            <div class="product-card live-deal">
                <div class="live-tag">LIVE</div>
                {render_image(p['image'])}
                <span class="category-badge">{p['category']}</span>
                <div class="title">{p['title']}</div>
                <div class="price">{p['price']}</div>
                <div class="desc">{p['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
            st.link_button("🛒 Amazon par kharidein", p["link"], use_container_width=True)

# ==================== ALL PRODUCTS GRID ====================
st.markdown("""
<div style="margin-top: 30px; margin-bottom: 10px;">
    <h3 style="color: var(--neon-cyan); font-family: 'Orbitron', sans-serif; text-transform: uppercase; letter-spacing: 1px; text-shadow: 0 0 10px var(--neon-cyan);">
        🛍️ ALL PRODUCTS
    </h3>
</div>
""", unsafe_allow_html=True)

cols = st.columns(3)
for idx, p in enumerate(filtered):
    if p["is_live"]:
        continue
    with cols[idx % 3]:
        st.markdown(f"""
        <div class="product-card">
            {render_image(p['image'])}
            <span class="category-badge">{p['category']}</span>
            <div class="title">{p['title']}</div>
            <div class="price">{p['price']}</div>
            <div class="desc">{p['desc']}</div>
        </div>
        """, unsafe_allow_html=True)
        st.link_button("🛒 Amazon par kharidein", p["link"], use_container_width=True)

# ==================== AMAZON DISCLAIMER ====================
st.markdown("""
<div class="disclaimer">
<strong>Amazon Associates Disclosure:</strong> TechDeals Live is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.in. Product prices and availability are subject to change. We may earn a commission from qualifying purchases at no extra cost to you.
</div>
""", unsafe_allow_html=True)
