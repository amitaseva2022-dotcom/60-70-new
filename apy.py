import streamlit as st
st.set_page_config(page_title="108 Dhanyavad App")

st.title("🙏 शरीर के प्रति 108 धन्यवाद - हर दिन 10 धन्यवाद ")

body_parts = ["61. धन्यवाद मेरा तंत्रिका तंत्र।",
"62. धन्यवाद मेरा अंतःस्रावी तंत्र।",
"63. धन्यवाद मेरा श्वसन तंत्र।",
"64. धन्यवाद मेरा पाचन तंत्र।",
"65. धन्यवाद मेरा परिसंचरण तंत्र।",
"66. धन्यवाद मेरा लसीका तंत्र।",
"67. धन्यवाद मेरा कंकाल तंत्र।",
"68. धन्यवाद मेरी रीढ़।",
"69. धन्यवाद मेरी हड्डियाँ।",
"70. धन्यवाद मेरी अस्थि-मज्जा।"
]
if "count" not in st.session_state:
    st.session_state.count = 60

part = body_parts[st.session_state.count % len(body_parts)]
st.header(part)

if st.button("धन्यवाद"):
    st.session_state.count += 1

st.progress(min(st.session_state.count / 70, 1.0))
st.write(f"Count: {st.session_state.count}/70")

if st.session_state.count >= 70:
    st.success("🎉 शाब्बास अभिनंदन आज के आपने 10 धन्यवाद पूरे किए ")