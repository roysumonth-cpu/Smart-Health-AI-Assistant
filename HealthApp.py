import streamlit as st

# Page Configuration
st.set_page_config(page_title="AI Health Assistant", page_icon="🏥")

# Header Section (Ekhane SSC 27 lekha ta muche deya hoyeche)
st.title("🏥 Smart AI Health-Bot")
st.write("Apnar shastho bishoyok prathomik poramorsher jonno nicher tottho gulo din.")

# User Input Section
name = st.text_input("Apnar Naam:")
age = st.number_input("Apnar Boyos:", min_value=1, max_value=120)

# Symptoms Selection
st.subheader("Apnar ki ki somossya hochhe?")
symptom_list = ["Jhor", "Pet Betha", "Kashi", "Sharir Betha", "Durbolota"]
selected_symptoms = st.multiselect("Lokkhon gulo bachai koro:", symptom_list)

# Logic Section (Ekhanei prottek ruger alada alada oshudh set kora hoyeche)
if st.button("Report Dekhun"):
    if name and selected_symptoms:
        st.markdown(f"### 📋 Health Report for {name}")
        st.write(f"*Boyos:* {age}")
        
        # Ekta ekta symptom check korar logic
        results = []
        
        if "Jhor" in selected_symptoms:
            results.append({
                "Rug": "Jhor",
                "Oshudh": "Napa ba Paracetamol (500mg)",
                "Poramorsho": "Prachur pani pan koro ebong bishram nao. Shorir thanda pani diye muche dite paro."
            })
            
        if "Pet Betha" in selected_symptoms:
            results.append({
                "Rug": "Gastic ba Pet Betha",
                "Oshudh": "Entacyd Plus ba Omeprazole",
                "Poramorsho": "Bhaja-pora ebong jhal khabaer bondho koro. Thanda dudh ba beshi kore pani khao."
            })
            
        if "Kashi" in selected_symptoms:
            results.append({
                "Rug": "Kashi ba Gola Betha",
                "Oshudh": "Tuspel ba Adulovas Syrup",
                "Poramorsho": "Kushum gorom pani diye gargle koro. Gorom cha ba modhu khete paro."
            })
            
        if "Sharir Betha" in selected_symptoms:
            results.append({
                "Rug": "Sharir Betha",
                "Oshudh": "Ace ba Napa Extend",
                "Poramorsho": "Betha beshi hole gorom shek dite paro. Bhari kaj theke biroto thako."
            })

        if "Durbolota" in selected_symptoms:
            results.append({
                "Rug": "Shorir Durbolota",
                "Oshudh": "Oral Saline (ORS) ba Vitamin C",
                "Poramorsho": "Dab-er pani, foler rosh ebong pustikor khabar khao."
            })

        # Report Display Table
        for item in results:
            st.info(f"*Somossya:* {item['Rug']}")
            st.success(f"*Somvabbo Oshudh:* {item['Oshudh']}")
            st.warning(f"*Poramorsho:* {item['Poramorsho']}")
            st.write("---")
            
        st.error("⚠️ Sorkari Sotorkobarta: Eta shudhu ekta Science Project. Oshudh khabar age oboshoy daktarer poramorsho nin.")
    
    else:
        st.error("Doya kore naam ebong kompokkhe ekta lokkhon select koro!")

# Sidebar BMI Section
st.sidebar.header("BMI Calculator")
weight = st.sidebar.number_input("Ojon (kg):", min_value=1.0)
height_ft = st.sidebar.number_input("Uchhota (Foot):", min_value=1.0)

if st.sidebar.button("BMI Check"):
    height_m = height_ft * 0.3048
    bmi = weight / (height_m ** 2)
    st.sidebar.write(f"Apnar BMI holo: {round(bmi, 2)}")
    if bmi < 18.5:
        st.sidebar.warning("Apnar ojon kom.")
    elif 18.5 <= bmi <= 24.9:
        st.sidebar.success("Apnar ojon thik ache.")
    else:
        st.sidebar.error("Apnar ojon beshi.")
