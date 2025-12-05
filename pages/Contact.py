import streamlit as st

st.set_page_config(page_title="Contact Us", page_icon="📬")

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("📬 Contact Us")

st.markdown('<div class="css-card">', unsafe_allow_html=True)
st.subheader("Get in Touch")
st.write("Have questions about the Kenitra real estate market? Send us a message.")

with st.form("contact_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    message = st.text_area("Message")
    submitted = st.form_submit_button("Send Message")
    
    if submitted:
        st.success(f"Thank you {name}! We have received your message. (Demo Only)")
st.markdown('</div>', unsafe_allow_html=True)

st.sidebar.info("📍 Office: Avenue Mohammed V, Kenitra\n📞 Phone: +212 600 00 00 00")