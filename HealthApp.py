import streamlit as st

# Page configuration for a professional look
st.set_page_config(
    page_title="Smart AI Health-Bot",
    page_icon="🏥",
    layout="centered"
)

# Custom CSS for better UI (Interface sundor korar jonno)
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #007bff;
        color: white;
    }
    .report-card {
        padding: 20px;
        border-radius: 15px;
        background-color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar Design
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/387/387561.png", width=100)
st.sidebar.title("Health Dashboard")
st.sidebar.info("এটি একটি AI ভিত্তিক প্রাথমিক স্বাস্থ্য সহকারী।")

# Main Header
st.title("🏥 Smart AI Health-Bot")
st.write("আপনার শারীরিক লক্ষণের ভিত্তিতে প্রাথমিক পরামর্শ নিন।")
st.divider()

# Input Section in Columns
col1, col2 = st.columns(2)
with col1:
    name = st.text_input("আপনার নাম লিখুন:", placeholder="যেমন: সুমনথ")
with col2:
    age = st.number_input("আপনার বয়স:", min_value=1, max_value=120, value=25)

# Symptoms Selection with Multiselect
st.subheader("শারীরিক লক্ষণসমূহ")
selected_symptoms = st.multiselect(
    "আপনার কি কি সমস্যা হচ্ছে? (একাধিক সিলেক্ট করা যাবে)",
    ["জ্বর", "পেট ব্যথা/গ্যাস্ট্রিক", "কাশি বা গলা ব্যথা", "শরীর ব্যথা", "দুর্বলতা"]
)

# Logic and Output Section
if st.button("রিপোর্ট জেনারেট করুন"):
    if name and selected_symptoms:
        st.subheader(f"📋 {name} এর জন্য স্বাস্থ্য রিপোর্ট")
        
        # Total Summary logic
        for symptom in selected_symptoms:
            with st.expander(f"🔍 {symptom} এর বিশ্লেষণ", expanded=True):
                if symptom == "জ্বর":
                    st.success("*সম্ভাব্য ওষুধ:* নাপা বা প্যারাসিটামল (৫০০ মি.গ্রা.)")
                    st.info("*পরামর্শ:* পর্যাপ্ত বিশ্রাম নিন এবং শরীর কুসুম গরম পানি দিয়ে মুছে দিন।")
                
                elif symptom == "পেট ব্যথা/গ্যাস্ট্রিক":
                    st.success("*সম্ভাব্য ওষুধ:* এন্টাসিড বা ওমেপ্রাজল (২০ মি.গ্রা.)")
                    st.info("*পরামর্শ:* ভাজা-পোড়া ও মশলাযুক্ত খাবার এড়িয়ে চলুন।")
                
                elif symptom == "কাশি বা গলা ব্যথা":
                    st.success("*সম্ভাব্য ওষুধ:* টুসপেল বা আদুলাভ্যাস সিরাপ")
                    st.info("*পরামর্শ:* কুসুম গরম পানিতে লবণ দিয়ে গার্গল করুন এবং আদা-চা পান করুন।")
                
                elif symptom == "শরীর ব্যথা":
                    st.success("*সম্ভাব্য ওষুধ:* এস বা নাপা এক্সটেন্ড")
                    st.info("*পরামর্শ:* ব্যথা বেশি হলে গরম সেঁক নিতে পারেন এবং ভারী কাজ করবেন না।")
                
                elif symptom == "দুর্বলতা":
                    st.success("*সম্ভাব্য ওষুধ:* ওরাল স্যালাইন (ORS) বা ভিটামিন-সি")
                    st.info("*পরামর্শ:* ডাবের পানি এবং পুষ্টিকর খাবার বেশি করে খান।")

        st.warning("⚠️ *সতর্কতা:* এটি শুধুমাত্র একটি সায়েন্স প্রজেক্ট। যে কোনো ওষুধ সেবনের আগে অবশ্যই রেজিস্টার্ড ডাক্তারের পরামর্শ নিন।")
    else:
        st.error("দয়া করে আপনার নাম লিখুন এবং অন্তত একটি লক্ষণ সিলেক্ট করুন।")

# Sidebar BMI Section
st.sidebar.divider()
st.sidebar.subheader("⚖️ BMI ক্যালকুলেটর")
w = st.sidebar.number_input("ওজন (কেজি):", min_value=1.0, value=60.0)
h_ft = st.sidebar.number_input("উচ্চতা (ফুট):", min_value=1.0, value=5.5)

if st.sidebar.button("BMI চেক করুন"):
    h_m = h_ft * 0.3048
    bmi = w / (h_m ** 2)
    st.sidebar.write(f"আপনার BMI স্কোর: *{round(bmi, 2)}*")
    if bmi < 18.5:
        st.sidebar.warning("আপনার ওজন স্বাভাবিকের চেয়ে কম।")
    elif 18.5 <= bmi <= 24.9:
        st.sidebar.success("আপনার ওজন একদম সঠিক আছে।")
    else:
        st.sidebar.error("আপনার ওজন অতিরিক্ত।")
        
