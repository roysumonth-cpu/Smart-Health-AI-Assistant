import streamlit as st

# Page configuration for a professional look
st.set_page_config(
    page_title="Smart AI Health-Bot",
    page_icon="🏥",
    layout="centered"
)

# Custom CSS (ইন্টারফেস এবং ডিজাইন সুন্দর করার জন্য)
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 3em;
        background-color: #28a745;
        color: white;
        font-weight: bold;
        border: none;
    }
    .stButton>button:hover {
        background-color: #218838;
        color: white;
    }
    footer {
        visibility: hidden;
    }
    .footer-text {
        text-align: center;
        color: #6c757d;
        padding: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar - Developer Info & BMI
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/387/387561.png", width=100)
st.sidebar.title("Health Dashboard")
st.sidebar.markdown(f"*Developer:* Sumonth Roy") # তোমার নাম এখানে থাকবে
st.sidebar.info("এটি একটি AI ভিত্তিক ডিজিটাল স্বাস্থ্য সহকারী।")

st.sidebar.divider()
st.sidebar.subheader("⚖️ BMI ক্যালকুলেটর")
w = st.sidebar.number_input("ওজন (কেজি):", min_value=1.0, value=60.0)
h_ft = st.sidebar.number_input("উচ্চতা (ফুট):", min_value=1.0, value=5.5)

if st.sidebar.button("BMI চেক করুন"):
    h_m = h_ft * 0.3048
    bmi = w / (h_m ** 2)
    st.sidebar.write(f"আপনার BMI স্কোর: *{round(bmi, 2)}*")
    if bmi < 18.5:
        st.sidebar.warning("আপনার ওজন কম।")
    elif 18.5 <= bmi <= 24.9:
        st.sidebar.success("আপনার ওজন সঠিক আছে।")
    else:
        st.sidebar.error("আপনার ওজন অতিরিক্ত।")

# Main Section
st.title("🏥 Smart AI Health-Bot")
st.write("আপনার শারীরিক লক্ষণের ভিত্তিতে দ্রুত প্রাথমিক পরামর্শ নিন।")
st.divider()

# Input Section
col1, col2 = st.columns(2)
with col1:
    name = st.text_input("আপনার নাম লিখুন:") 
with col2:
    age = st.number_input("আপনার বয়স:", min_value=1, max_value=120, value=25)

# Symptoms Selection
st.subheader("আপনার লক্ষণগুলো নির্বাচন করুন")
symptom_options = ["জ্বর", "পেট ব্যথা/গ্যাস্ট্রিক", "কাশি বা গলা ব্যথা", "শরীর ব্যথা", "দুর্বলতা"]
selected_symptoms = st.multiselect(
    "আপনার কি কি সমস্যা হচ্ছে? (এক বা একাধিক সিলেক্ট করুন)",
    symptom_options
)

# Full Logic & Diagnosis Section
if st.button("রিপোর্ট জেনারেট করুন"):
    if name and selected_symptoms:
        st.markdown(f"### 📋 {name}-এর জন্য স্বাস্থ্য রিপোর্ট")
        
        for symptom in selected_symptoms:
            with st.expander(f"🔍 {symptom} এর জন্য পরামর্শ", expanded=True):
                if symptom == "জ্বর":
                    st.success("*সম্ভাব্য ওষুধ:* নাপা বা প্যারাসিটামল (৫০০ মি.গ্রা.)")
                    st.info("*পরামর্শ:* প্রচুর পানি পান করুন এবং পর্যাপ্ত বিশ্রাম নিন। শরীর স্পঞ্জ করে দিন।")
                
                elif symptom == "পেট ব্যথা/গ্যাস্ট্রিক":
                    st.success("*সম্ভাব্য ওষুধ:* এন্টাসিড প্লাস বা ওমেপ্রাজল (২০ মি.গ্রা.)")
                    st.info("*পরামর্শ:* ভাজা-পোড়া, মশলাযুক্ত খাবার ও ধূমপান এড়িয়ে চলুন।")
                
                elif symptom == "কাশি বা গলা ব্যথা":
                    st.success("*সম্ভাব্য ওষুধ:* টুসপেল বা আদুলাভ্যাস সিরাপ")
                    st.info("*পরামর্শ:* কুসুম গরম পানিতে লবণ দিয়ে গার্গল করুন এবং আদা-চা পান করুন।")
                
                elif symptom == "শরীর ব্যথা":
                    st.success("*সম্ভাব্য ওষুধ:* এস বা নাপা এক্সটেন্ড (৬৬৫ মি.গ্রা.)")
                    st.info("*পরামর্শ:* ব্যথার স্থানে গরম সেঁক নিতে পারেন। কঠোর পরিশ্রম থেকে বিরত থাকুন।")
                
                elif symptom == "দুর্বলতা":
                    st.success("*সম্ভাব্য ওষুধ:* ওরাল স্যালাইন (ORS) বা ভিটামিন-সি সমৃদ্ধ খাবার")
                    st.info("*পরামর্শ:* ডাবের পানি, তাজা ফলের রস এবং প্রোটিন সমৃদ্ধ খাবার খান।")

        st.warning("⚠️ *সতর্কতা:* এটি শুধুমাত্র একটি বিজ্ঞান মেলা প্রজেক্ট। যে কোনো ওষুধ সেবনের আগে অবশ্যই রেজিস্টার্ড ডাক্তারের পরামর্শ নিন।")
    else:
        st.error("দয়া করে নাম লিখুন এবং অন্তত একটি লক্ষণ সিলেক্ট করুন!")

# Emergency Numbers
st.divider()
st.subheader("📞 সরকারি জরুরি সহায়তা নম্বরসমূহ")
c1, c2, c3 = st.columns(3)
with c1:
    st.error("🚑 *৯৯৯*")
    st.caption("জাতীয় জরুরি সেবা")
with c2:
    st.warning("👩‍⚕️ *১৬২৬৩*")
    st.caption("স্বাস্থ্য বাতায়ন")
with c3:
    st.info("🔥 *১০২*")
    st.caption("ফায়ার সার্ভিস")

# Footer with Developer Name
st.markdown(f"""
    <div class="footer-text">
        <hr>
        Developed by <b>Sumonth Roy</b> | 2026 Science Fair Project
    </div>
    """, unsafe_allow_html=True)
