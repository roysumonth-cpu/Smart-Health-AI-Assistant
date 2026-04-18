import streamlit as st

# App-er header ebong design
st.set_page_config(page_title="Health AI Assistant", page_icon="🏥")
st.title("🏥 Smart Health AI Assistant")
st.write("Apnar symptoms gulo niche select korun:")

# Patient details
name = st.text_input("Rogir Naam likhun:")

# Symptoms check box
jhor = st.checkbox("Apnar ki jhor ache?")
kashi = st.checkbox("Apnar ki kashi ache?")
pete_betha = st.checkbox("Apnar ki pete betha ache?")
durbolota = st.checkbox("Shorir ki khub durbol lage?")

# AI Logic button
if st.button("Generate Diagnostic Report"):
    if name:
        st.subheader(f"Report for: {name}")
        
        # Logic analysis
        if jhor and kashi:
            st.error("Somvabyo Rog: Seasonal Flu (Thanda-Jhor)")
            st.info("Advice: Ushno gorom jol khan ebong rest nin.")
        elif pete_betha:
            st.error("Somvabyo Rog: Gastric ba Food Poisoning")
            st.info("Advice: Vajapora khabar bondho korun ebong ORS khan.")
        elif jhor and durbolota:
            st.error("Somvabyo Rog: Viral Fever")
            st.info("Advice: Druto doctor-er poramorsho nin.")
        else:
            st.success("Result: Temon gurutoro kichu bojha jachche na.")
            st.write("Advice: Sustho thakar jonno prachur jol khan.")
            
        st.warning("সতর্কবার্তা: এটি কেবল একটি সায়েন্স ফেয়ার প্রজেক্ট। চিকিৎসার জন্য ডাক্তারের পরামর্শ নিন।")
    else:
        st.info("Doyakor rogir naam likhun.")