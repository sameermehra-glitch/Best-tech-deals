import streamlit as st

st.set_page_config(page_title="Amazon Affiliate Deals", page_icon="🔥", layout="wide")

st.title("🔥 Best Tech Deals")
st.markdown("---")

# Apne products yahan add karo
products = [
    {
        "title": "boAt Smart Watch",
        "image": "https://ibb.co/mrq4MTkN",
        "price": "₹1,999",
        "link": "https://amazon.in/your-affiliate-link-1"
    },
    {
        "title": "Realme Earbuds",
        "image": "https://images.unsplash.com/photo-1590658268037-6bf12275a87f?auto=format&fit=crop&w=400&q=80",
        "price": "₹999",
        "link": "https://amazon.in/your-affiliate-link-2"
    },
    {
        "title": "Mi Power Bank",
        "image": "https://images.unsplash.com/photo-1591063222229-b2e1c34e571e?auto=format&fit=crop&w=400&q=80",
        "price": "₹1,499",
        "link": "https://amazon.in/your-affiliate-link-3"
    }
]

# 3 column mein dikhayein
cols = st.columns(3)

for i, p in enumerate(products):
    with cols[i % 3]:
        st.image(p["image"], use_container_width=True)
        st.subheader(p["title"])
        st.write("💰 Price:", p["price"])
        st.markdown(f"[👉 Amazon se Khareedein]({p['link']})", unsafe_allow_html=True)
        st.markdown("---")
