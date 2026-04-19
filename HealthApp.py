
import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="Smart AI Health-Bot", page_icon="🤖", layout="wide")

# 2. Custom CSS (Design thik korar jonno)
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button { 
        width: 100%; 
        border-radius: 10px; 
        background-color: #2e7d32; 
        color: white;
        font-weight: bold;
        height: 3em;
    }
    .report-box { 
        padding: 25px; 
        border-radius: 15px; 
        background-color: white; 
        box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
        border-top: 8px solid #2e7d32;
        margin-top: 20px;
    }
    .med-tag {
        color: #d32f2f;
        font-weight: bold;
    }
    h1 { color: #1b5e20; }
    </style>
    """, unsafe_allow_html=True)

# 3. Header Section
st.title("🤖 Smart AI Health-Bot")
st.write("### Advanced Digital Health Diagnostic Assistant")
st.write("---")

# 4. Sidebar for Health Tools
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/387/387561.png", width=100)
    st.header("🛠️ Diagnostic Tools")
    st.subheader("BMI Calculator")
    weight = st.number_input("Weight (kg):", min_value=1.0, value=65.0, key="w_input")
    height_cm = st.number_input("Height (cm):", min_value=1.0, value=170.0, key="h_input")
    
    if st.button("Check BMI"):
        height_m = height_cm / 100
        bmi = round(weight / (height_m ** 2), 2)
        st.info(f"Your BMI is: {bmi}")
        if bmi < 18.5: st.warning("Status: Underweight")
        elif 18.5 <= bmi < 25: st.success("Status: Healthy Weight")
        else: st.error("Status: Overweight")
    
    st.write("---")
    st.write("*Developer:* Sumonth Roy")
    st.write("*Session:* SSC 2027")

# 5. Main Content with Tabs
tab1, tab2, tab3 = st.tabs(["🩺 AI Diagnostic", "🥦 Healthy Habits", "📞 Emergency"])

with tab1:
    st.write("### Patient Information & Symptoms")
    c1, c2 = st.columns(2)
    with c1:
        p_name = st.text_input("Full Name of Patient:", key="p_name")
        p_age = st.number_input("Age:", min_value=1, max_value=110, value=20, key="p_age")
    with c2:
        p_gender = st.selectbox("Gender:", ["Male", "Female", "Other"], key="p_gen")
        
    st.write("---")
    st.write("#### Select all that apply:")
    symptoms = st.multiselect("Ki ki somossya hochche?", 
                             ["Jhor (Fever)", "Kashi (Cough)", "Matha betha (Headache)", 
                              "Pet betha (Stomach Pain)", "Durbolota (Weakness)", 
                              "Shas-kosto (Breathing Problem)", "Gaye betha (Body Ache)"], key="symp")

    if st.button("Generate Smart AI Report"):
        if p_name and symptoms:
            st.markdown("<div class='report-box'>", unsafe_allow_html=True)
            st.subheader(f"📋 Health Report for {p_name}")
            st.write(f"*Age:* {p_age} | *Gender:* {p_gender}")
            
            # Diagnostic Logic with Medicine
            result = "Common Cold ba Fatigue."
            advice = "Beshi kore jol khan ebong rest nin."
            meds = "Vitamin-C (Ceevit) dine 1-ti kore khan."
            
            if "Shas-kosto (Breathing Problem)" in symptoms:
                result = "Respiratory Issue (Fu-sh-fu-sh-er somossya)."
                advice = "Emergency: Doyakore doctor-er sathe jogajog korun."
                meds = "Doctor-er poramorsho chara kono medicine khaben na."
            elif "Jhor (Fever)" in symptoms or "Gaye betha (Body Ache)" in symptoms:
                result = "Viral Fever ba Seasonal Flu."
                advice = "Sathe jol-potti nin ebong prachur jol pan korun."
                meds = "Napa ba Ace (Paracetamol) 500mg dine 3 bar bhora pete khan."
            elif "Pet betha (Stomach Pain)" in symptoms:
                result = "Gastritis ba Acidity."
                advice = "Bhaja-pora khabar bondho korun ebong ORS khan."
                meds = "Seclo ba Maxpro 20mg (Khabarer 30 min age)."
            elif "Kashi (Cough)" in symptoms:
                result = "Throat Infection ba Kashi."
                advice = "Gorom joler bhaf (steam) nin."
                meds = "Tusca ba Adryl Syrup dine 2-3 bar khan."

            st.markdown(f"*Primary Analysis:* {result}")
            st.markdown(f"*Medicine:* <span class='med-tag'>{meds}</span>", unsafe_allow_html=True)
            st.markdown(f"*Advice:* {advice}")
            st.markdown("</div>", unsafe_allow_html=True)
            st.warning("সতর্কবার্তা: এটি একটি সায়েন্স প্রজেক্ট মাত্র। ডাক্তারী পরামর্শের বিকল্প নয়।")
        else:
            st.error("Doyakore Patient-er naam ebong symptoms select korun.")

with tab2:
    st.write("### Lifestyle Tips for SSC Students")
    st.success("1. Protidin 7-8 ghonta ghuman.")
    st.success("2. Porashonar majhe majhe 10 min break nin.")
    st.success("3. Vitamin jukto khabar khan.")
    st.success("4. Screen time komanor chesta korun.")

with tab3:
    st.write("### Emergency Contacts (Bangladesh)")
    st.error("🚨 National Emergency: 999")
    st.error("🚑 Ambulance Service: 10655")
