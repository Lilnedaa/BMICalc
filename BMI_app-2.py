import streamlit as st
import math
import time
import random

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="BMI Universe",
    page_icon="💪",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Language Setup ────────────────────────────────────────────────────────────
if "lang" not in st.session_state:
    st.session_state.lang = "ar"

TEXTS = {
    "ar": {
        "title": "كاشف كتلة جسمك",
        "subtitle": "مؤشر كتلة الجسم · محلل الصحة",
        "tab_calc": "⚖️ احسب",
        "tab_history": "📊 السجل",
        "tab_about": "ℹ️ عن BMI",
        "unit_label": "نظام القياس",
        "unit_metric": "الطول (كجم / م)",
        "unit_imperial": "إالطول (متر / قدم)",
        "weight_kg": "⚖️ الوزن (كجم)",
        "weight_lbs": "⚖️ الوزن (رطل)",
        "height_m": "📏 الطول (م)",
        "height_ft": "📏 الطول (قدم)",
        "height_in": "+ بوصة",
        "advanced": "🔬 مدخلات متقدمة (للسعرات والعمر البيولوجي)",
        "age": "العمر",
        "gender": "الجنس",
        "activity": "مستوى النشاط",
        "male": "ذكر",
        "female": "أنثى",
        "no_say": "أفضل عدم الذكر",
        "sedentary": "خامل",
        "light": "خفيف",
        "moderate": "متوسط",
        "active": "نشيط",
        "very_active": "نشيط جداً",
        "calc_btn": "✦ احسب كتلة جسمي ✦",
        "ideal": "مثالي",
        "tdee_label": "🔥 السعرات اليومية",
        "who_scale": "مقياس WHO للكتلة",
        "bio_age_title": "🧬 عمرك البيولوجي",
        "bio_age_msg_young": "جسمك يعمل بكفاءة عمر",
        "bio_age_msg_old": "جسمك تحت ضغط يعادل عمر",
        "bio_age_equal": "عمرك الحقيقي يطابق عمرك البيولوجي — رائع!",
        "share_title": "📤 شارك النتيجة مع صديقك!",
        "share_msg": "كتلتي البدنية {bmi} — {cat}!\nعمري البيولوجي {bio}!\nأنا أفضل من {pct}% من الناس في عمري 💪\nجرّب أنت: حمّل تطبيق BMI Universe",
        "copy_share": "📋 انسخ النص للمشاركة",
        "copied": "✅ تم النسخ!",
        "body_report_title": "📋 تقرير تحليل الجسم",
        "excess_label": "الوزن الزائد",
        "deficit_label": "الوزن الناقص",
        "comparison_title": "🏆 مقارنتك بالمتوسط",
        "better_than": "أنت أفضل من",
        "of_people": "من الناس في عمرك",
        "road_title": "🎯 خطتك للوصول للوزن المثالي",
        "road_lose": "تحتاج تخسر",
        "road_gain": "تحتاج تزيد",
        "road_perfect": "أنت بالفعل في النطاق المثالي! 🎉",
        "road_kg": "كجم",
        "road_tip1": "💧 اشرب 8 أكواب ماء يومياً",
        "road_tip2": "🚶 30 دقيقة مشي يومياً",
        "road_tip3": "🥗 قلل السكريات والمقليات",
        "road_tip4": "😴 نم 7-8 ساعات كل ليلة",
        "road_tip5": "💪 تمارين قوة 3 مرات أسبوعياً",
        "road_tip6": "🍌 زد البروتين والكالوري الصحية",
        "road_tip7": "🏋️ تمارين بناء عضل مع طبيب",
        "road_tip8": "🥑 دهون صحية وكالوري كافية",
        "history_label": "سجل الحسابات",
        "no_history": "لا توجد حسابات بعد.\nاذهب لتبويب الحساب للبدء.",
        "trend_label": "مسار BMI",
        "entries_label": "المدخلات",
        "clear_history": "🗑️ مسح السجل",
        "session_calc": "حساب تم هذه الجلسة",
        "about_title": "ما هو BMI؟",
        "about_body": "مؤشر كتلة الجسم (BMI) قيمة رقمية تُحسب من الوزن والطول. يُستخدم كأداة مبدئية لتحديد فئات الوزن التي قد تؤدي لمشاكل صحية.",
        "formula": "BMI = الوزن (كجم) ÷ الطول² (م²)",
        "limits_title": "حدود BMI",
        "limits_body": "⚠️ لا يفرّق بين الدهون والعضلات.\n⚠️ لا يأخذ العمر أو الجنس أو الكثافة العظمية بالحسبان.\n⚠️ الرياضيون قد يظهرون بوزن زائد.\n⚠️ استشر طبيبك دائماً.",
        "better_title": "مؤشرات أفضل بجانب BMI",
        "better_body": "🔬 نسبة الخصر للورك\n🔬 نسبة الدهون (DEXA)\n🔬 ضغط الدم ولوحة الدهون\n🔬 قياس الدهون الحشوية",
        "footer": "BMI UNIVERSE · للأغراض التعليمية فقط · ليس نصيحة طبية",
        "categories": {
            "Underweight": "نقص وزن",
            "Normal": "طبيعي",
            "Overweight": "زيادة وزن",
            "Obese": "سمنة",
        },
        "who_categories": {
            "Severely Underweight": "نقص وزن حاد",
            "Underweight": "نقص وزن",
            "Normal": "طبيعي",
            "Overweight": "زيادة وزن",
            "Obese Class I": "سمنة مرحلة 1",
            "Obese Class II": "سمنة مرحلة 2",
            "Obese Class III": "سمنة مرحلة 3",
        },
        "excess_objects": {
            0.5: "وزن حذاء رياضي",
            1.0: "زجاجة ماء كبيرة",
            2.0: "حقيبة سكر",
            3.0: "مجموعة كتب دراسية",
            4.5: "ولد حديث الولادة 👶",
            7.0: "ثلاثة أرغفة خبز",
            10.0: "حقيبة مدرسية ممتلئة",
            15.0: "بطيخة كبيرة",
            20.0: "كيس أسمنت",
            30.0: "طفل عمره سنتين",
        },
        "lang_btn": "🇬🇧 English",
    },
    "en": {
        "title": "BMI UNIVERSE",
        "subtitle": "Body Mass Index · Health Explorer",
        "tab_calc": "⚖️ Calculate",
        "tab_history": "📊 History",
        "tab_about": "ℹ️ About BMI",
        "unit_label": "Unit System",
        "unit_metric": "Metric (kg / m)",
        "unit_imperial": "Imperial (lbs / ft & in)",
        "weight_kg": "⚖️ Weight (kg)",
        "weight_lbs": "⚖️ Weight (lbs)",
        "height_m": "📏 Height (m)",
        "height_ft": "📏 Height (ft)",
        "height_in": "+ inches",
        "advanced": "🔬 Advanced Inputs (for TDEE & Biological Age)",
        "age": "Age",
        "gender": "Gender",
        "activity": "Activity Level",
        "male": "Male",
        "female": "Female",
        "no_say": "Prefer not to say",
        "sedentary": "Sedentary",
        "light": "Light",
        "moderate": "Moderate",
        "active": "Active",
        "very_active": "Very Active",
        "calc_btn": "✦ CALCULATE MY BMI ✦",
        "ideal": "Ideal",
        "tdee_label": "🔥 TDEE",
        "who_scale": "WHO BMI Scale",
        "bio_age_title": "🧬 Your Biological Age",
        "bio_age_msg_young": "Your body functions like someone aged",
        "bio_age_msg_old": "Your body is under stress equivalent to age",
        "bio_age_equal": "Your real age matches your biological age — great!",
        "share_title": "📤 Share with Your Friends!",
        "share_msg": "My BMI is {bmi} — {cat}!\nMy Biological Age: {bio}!\nI'm better than {pct}% of people my age 💪\nTry it yourself: Download BMI Universe",
        "copy_share": "📋 Copy to Share",
        "copied": "✅ Copied!",
        "body_report_title": "📋 Full Body Analysis Report",
        "excess_label": "Excess Weight",
        "deficit_label": "Weight Deficit",
        "comparison_title": "🏆 How You Compare",
        "better_than": "You're better than",
        "of_people": "of people your age",
        "road_title": "🎯 Your Roadmap to Ideal Weight",
        "road_lose": "You need to lose",
        "road_gain": "You need to gain",
        "road_perfect": "You're already in the ideal range! 🎉",
        "road_kg": "kg",
        "road_tip1": "💧 Drink 8 cups of water daily",
        "road_tip2": "🚶 30 min walk every day",
        "road_tip3": "🥗 Cut sugar and fried foods",
        "road_tip4": "😴 Sleep 7–8 hours nightly",
        "road_tip5": "💪 Strength training 3x/week",
        "road_tip6": "🍌 Increase protein and healthy calories",
        "road_tip7": "🏋️ Muscle-building workouts with guidance",
        "road_tip8": "🥑 Healthy fats and sufficient calories",
        "history_label": "Your BMI Log",
        "no_history": "No calculations yet.\nHead to the Calculate tab to begin.",
        "trend_label": "BMI Trend",
        "entries_label": "Log Entries",
        "clear_history": "🗑️ Clear History",
        "session_calc": "calculation(s) tracked this session",
        "about_title": "What is BMI?",
        "about_body": "Body Mass Index (BMI) is a simple numerical value calculated from a person's weight and height. It provides a general screening tool to identify weight categories that may lead to health problems.",
        "formula": "BMI = weight (kg) ÷ height² (m²)",
        "limits_title": "Limitations",
        "limits_body": "⚠️ BMI does not distinguish between fat and muscle mass.\n⚠️ It does not account for age, sex, ethnicity, or bone density.\n⚠️ Athletes may appear overweight due to high muscle mass.\n⚠️ Always consult a healthcare professional.",
        "better_title": "Better Indicators to Combine with BMI",
        "better_body": "🔬 Waist-to-hip ratio\n🔬 Body fat percentage (DEXA scan)\n🔬 Blood pressure & lipid panels\n🔬 Visceral fat measurement",
        "footer": "BMI UNIVERSE · FOR EDUCATIONAL USE ONLY · NOT MEDICAL ADVICE",
        "categories": {
            "Underweight": "Underweight",
            "Normal": "Normal",
            "Overweight": "Overweight",
            "Obese": "Obese",
        },
        "who_categories": {
            "Severely Underweight": "Severely Underweight",
            "Underweight": "Underweight",
            "Normal": "Normal",
            "Overweight": "Overweight",
            "Obese Class I": "Obese Class I",
            "Obese Class II": "Obese Class II",
            "Obese Class III": "Obese Class III",
        },
        "excess_objects": {
            0.5: "a sports shoe weight",
            1.0: "a large water bottle",
            2.0: "a bag of sugar",
            3.0: "a set of textbooks",
            4.5: "a newborn baby 👶",
            7.0: "three loaves of bread",
            10.0: "a full school backpack",
            15.0: "a large watermelon",
            20.0: "a bag of cement",
            30.0: "a 2-year-old child",
        },
        "lang_btn": "🇸🇦 العربية",
    }
}

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700;800&family=Space+Grotesk:wght@400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Tajawal', 'Space Grotesk', sans-serif;
    background-color: #f0f4ff;
    color: #1e293b;
}

.stApp {
    background: linear-gradient(135deg, #e8f0fe 0%, #f5f0ff 50%, #fce7f3 100%);
    min-height: 100vh;
}

.hero-title {
    font-family: 'Tajawal', sans-serif;
    font-weight: 800;
    font-size: clamp(2rem, 5vw, 3.2rem);
    background: linear-gradient(135deg, #4f46e5, #7c3aed, #db2777);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-align: center;
    line-height: 1.2;
    margin-bottom: 0;
}

.hero-sub {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.8rem;
    color: #7c3aed;
    text-align: center;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-top: 6px;
    margin-bottom: 28px;
}

.glass-card {
    background: rgba(255,255,255,0.75);
    border: 1px solid rgba(139,92,246,0.15);
    border-radius: 20px;
    padding: 24px 28px;
    margin: 14px 0;
    backdrop-filter: blur(10px);
    box-shadow: 0 4px 24px rgba(79,70,229,0.07);
}

.bmi-display {
    text-align: center;
    padding: 28px 0 16px;
}

.bmi-number {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 5.5rem;
    font-weight: 700;
    line-height: 1;
    letter-spacing: -3px;
}

.bmi-label {
    font-family: 'Tajawal', sans-serif;
    font-size: 1.4rem;
    font-weight: 700;
    letter-spacing: 1px;
    margin-top: 6px;
}

.cat-underweight { color: #0ea5e9; }
.cat-normal      { color: #16a34a; }
.cat-overweight  { color: #d97706; }
.cat-obese       { color: #dc2626; }

.bmi-bar-wrap {
    margin: 20px 0;
    position: relative;
}

.bmi-bar-track {
    height: 12px;
    border-radius: 999px;
    background: linear-gradient(90deg, #38bdf8 0%, #4ade80 30%, #fbbf24 65%, #f87171 100%);
    position: relative;
}

.bmi-bar-needle {
    position: absolute;
    top: -6px;
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: white;
    border: 3px solid #4f46e5;
    box-shadow: 0 2px 12px rgba(79,70,229,0.4);
    transform: translateX(-50%);
}

.fun-fact {
    background: rgba(79,70,229,0.07);
    border-left: 3px solid #7c3aed;
    border-radius: 0 12px 12px 0;
    padding: 12px 16px;
    font-size: 0.88rem;
    color: #5b21b6;
    line-height: 1.6;
    margin: 12px 0;
}

.planet-badge {
    font-size: 3.5rem;
    animation: float 3s ease-in-out infinite;
    display: block;
    text-align: center;
}

@keyframes float {
    0%, 100% { transform: translateY(0); }
    50%       { transform: translateY(-10px); }
}

.metric-pill {
    background: rgba(79,70,229,0.08);
    border: 1px solid rgba(79,70,229,0.2);
    border-radius: 50px;
    padding: 7px 18px;
    font-size: 0.82rem;
    color: #4f46e5;
    display: inline-block;
    margin: 4px;
    font-weight: 600;
}

/* Report card */
.report-card {
    background: rgba(255,255,255,0.85);
    border-radius: 16px;
    padding: 20px;
    margin: 12px 0;
    border: 1px solid rgba(139,92,246,0.15);
    box-shadow: 0 2px 12px rgba(79,70,229,0.06);
}

.report-indicator {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 10px 0;
    border-bottom: 1px solid rgba(0,0,0,0.06);
    font-size: 0.88rem;
}

.indicator-bar {
    height: 8px;
    border-radius: 999px;
    background: #e2e8f0;
    flex: 1;
    margin: 0 12px;
    position: relative;
    overflow: hidden;
}

.indicator-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.5s ease;
}

/* Comparison badge */
.compare-badge {
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    color: white;
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    margin: 12px 0;
}

.compare-pct {
    font-size: 3.5rem;
    font-weight: 800;
    line-height: 1;
}

/* Bio age card */
.bio-age-card {
    background: linear-gradient(135deg, #fce7f3, #ede9fe);
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    margin: 12px 0;
    border: 1px solid rgba(219,39,119,0.15);
}

.bio-age-number {
    font-size: 4rem;
    font-weight: 800;
    color: #db2777;
    line-height: 1;
}

/* Share card */
.share-card {
    background: linear-gradient(135deg, #eff6ff, #faf5ff);
    border: 2px dashed #7c3aed;
    border-radius: 16px;
    padding: 20px;
    margin: 12px 0;
    text-align: center;
}

/* Road to ideal */
.road-step {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    padding: 10px 0;
    border-bottom: 1px solid rgba(0,0,0,0.05);
    font-size: 0.9rem;
}

.road-icon {
    font-size: 1.2rem;
    min-width: 28px;
}

/* History */
.history-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 0;
    border-bottom: 1px solid rgba(0,0,0,0.05);
    font-size: 0.82rem;
    color: #475569;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    background: transparent !important;
}

.stTabs [data-baseweb="tab"] {
    background: rgba(255,255,255,0.8) !important;
    border-radius: 50px !important;
    border: 1px solid rgba(79,70,229,0.15) !important;
    color: #64748b !important;
    font-family: 'Tajawal', sans-serif !important;
    padding: 8px 20px !important;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
    color: white !important;
    border-color: transparent !important;
}

.section-label {
    font-size: 0.72rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #94a3b8;
    margin-bottom: 10px;
    font-weight: 600;
}

.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
    color: white !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 14px 32px !important;
    font-family: 'Tajawal', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    cursor: pointer !important;
    box-shadow: 0 4px 20px rgba(79,70,229,0.3) !important;
}

div[data-testid="stNumberInput"] input {
    background: rgba(255,255,255,0.9) !important;
    border: 1px solid rgba(79,70,229,0.2) !important;
    border-radius: 10px !important;
    color: #1e293b !important;
}

div[data-testid="stSelectbox"] > div > div {
    background: rgba(255,255,255,0.9) !important;
    border: 1px solid rgba(79,70,229,0.2) !important;
    border-radius: 10px !important;
    color: #1e293b !important;
}

hr { border-color: rgba(79,70,229,0.1) !important; }
</style>
""", unsafe_allow_html=True)


# ── Helper functions ──────────────────────────────────────────────────────────

def calculate_bmi(weight_kg, height_m):
    return weight_kg / (height_m ** 2)

def get_category(bmi):
    if bmi < 18.5:
        return "Underweight", "cat-underweight", "🪐"
    elif bmi < 25:
        return "Normal", "cat-normal", "🌍"
    elif bmi < 30:
        return "Overweight", "cat-overweight", "🌙"
    else:
        return "Obese", "cat-obese", "☄️"

def bmi_needle_percent(bmi):
    clamped = max(10, min(45, bmi))
    return (clamped - 10) / 35 * 100

def ideal_weight_range(height_m):
    low  = 18.5 * (height_m ** 2)
    high = 24.9 * (height_m ** 2)
    return low, high

def calories_tdee(weight_kg, height_cm, age, gender, activity):
    if gender in ["Male", "ذكر"]:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
    factors = {"Sedentary": 1.2, "Light": 1.375, "Moderate": 1.55, "Active": 1.725, "Very Active": 1.9,
               "خامل": 1.2, "خفيف": 1.375, "متوسط": 1.55, "نشيط": 1.725, "نشيط جداً": 1.9}
    return bmr * factors.get(activity, 1.375)

def calculate_biological_age(bmi, real_age):
    """Estimate biological age based on BMI deviation from normal."""
    if bmi < 18.5:
        deviation = (18.5 - bmi) * 0.8
        return max(real_age - 1, real_age + int(deviation * 0.5))
    elif bmi <= 22:
        return real_age - 3
    elif bmi <= 24.9:
        return real_age - 1
    elif bmi <= 27.5:
        return real_age + 2
    elif bmi <= 30:
        return real_age + 4
    elif bmi <= 35:
        return real_age + 7
    else:
        return real_age + 12

def percentile_better_than(bmi, age):
    """Estimate what % of same-age people the user is better than."""
    # Based on rough population BMI distributions
    if bmi < 18.5:
        base = 5
    elif bmi < 22:
        base = 82
    elif bmi < 25:
        base = 68
    elif bmi < 27.5:
        base = 48
    elif bmi < 30:
        base = 32
    elif bmi < 35:
        base = 18
    else:
        base = 7
    # Age adjustment
    if age < 30:
        adj = 5
    elif age < 45:
        adj = 0
    elif age < 60:
        adj = -5
    else:
        adj = -8
    return max(3, min(97, base + adj))

def get_excess_object(kg, T):
    """Return a relatable object comparison for excess weight."""
    objects = T["excess_objects"]
    best_key = None
    for threshold in sorted(objects.keys()):
        if abs(kg - threshold) < abs(kg - (best_key or threshold)):
            best_key = threshold
    if best_key is None:
        best_key = sorted(objects.keys())[-1]
    return objects[best_key]

FUN_FACTS = {
    "ar": [
        "💡 ابتكر مؤشر كتلة الجسم عالم بلجيكي في القرن التاسع عشر — عمره قرابة 200 سنة!",
        "🚀 على القمر، وزنك سيكون 16% من وزنك على الأرض — كلنا نقص وزن هناك!",
        "🏋️ كثير من الرياضيين يقعون في خانة 'زيادة وزن' بسبب كتلة العضلات.",
        "🧬 BMI لا يفرق بين الدهون والعضلات والعظام.",
        "⚡ خسارة 5-10% من الوزن تُحسّن مؤشرات الصحة بشكل ملحوظ.",
        "🎯 مشي 1 كم يومياً يساعد في الحفاظ على وزن مستقر.",
    ],
    "en": [
        "💡 BMI was invented by a Belgian mathematician in the 1830s — it's nearly 200 years old!",
        "🚀 On the Moon, you'd weigh ~16.5% of your Earth weight — everyone would be 'underweight'!",
        "🏋️ Many elite athletes have a BMI in the 'overweight' range due to high muscle mass.",
        "🧬 BMI doesn't distinguish between fat, muscle, or bone.",
        "⚡ Losing just 5–10% of body weight can significantly improve health markers.",
        "🎯 A 1 km daily walk can help maintain a stable BMI over time.",
    ]
}

MOTIVATIONAL = {
    "ar": {
        "Underweight": ["جسمك يحتاج مزيداً من التغذية — غذّه بحب 🌱", "مكاسب صغيرة ومتواصلة تصنع فارقاً كبيراً 🌟"],
        "Normal": ["أنت في النطاق الذهبي — حافظ على هذا المسار! 🌍", "التوازن قوتك الخارقة — واصل 🚀"],
        "Overweight": ["كل رحلة تبدأ بخطوة — أنت قادر 💪", "تغييرات صغيرة تتراكم وتصنع تحولاً كبيراً ⚡"],
        "Obese": ["رحلتك الصحية حقيقية وقيّمة — كل خيار إيجابي يهم 💙", "التغيير ممكن — يبدأ من اليوم 🌅"],
    },
    "en": {
        "Underweight": ["Your body needs more fuel — nourish it with love 🌱", "Small, consistent gains make a universe of difference 🌟"],
        "Normal": ["You're in the sweet spot — keep riding this orbit! 🌍", "Balance is your superpower — maintain the momentum 🚀"],
        "Overweight": ["Every journey starts with a single step — you've got this 💪", "Small lifestyle shifts compound into massive change ⚡"],
        "Obese": ["Your health journey is valid — every positive choice matters 💙", "Change is possible; it begins with today's choices 🌅"],
    }
}

# ── Session state ─────────────────────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []
if "streak" not in st.session_state:
    st.session_state.streak = 0
if "copied" not in st.session_state:
    st.session_state.copied = False

# ── Language Toggle ───────────────────────────────────────────────────────────
lang = st.session_state.lang
T = TEXTS[lang]

col_lang1, col_lang2, col_lang3 = st.columns([1, 2, 1])
with col_lang3:
    if st.button(T["lang_btn"], key="lang_toggle"):
        st.session_state.lang = "en" if lang == "ar" else "ar"
        st.rerun()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown(f'<h1 class="hero-title">{T["title"]}</h1>', unsafe_allow_html=True)
st.markdown(f'<p class="hero-sub">{T["subtitle"]}</p>', unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs([T["tab_calc"], T["tab_history"], T["tab_about"]])

# ══════════════════════════════════════════════════════════════
# TAB 1 — CALCULATE
# ══════════════════════════════════════════════════════════════
with tab1:

    st.markdown(f'<div class="section-label">{T["unit_label"]}</div>', unsafe_allow_html=True)
    unit = st.radio("", [T["unit_metric"], T["unit_imperial"]], horizontal=True, label_visibility="collapsed")

    col1, col2 = st.columns(2)

    with col1:
        if unit == T["unit_metric"]:
            weight_kg = st.number_input(T["weight_kg"], min_value=1.0, max_value=500.0, value=70.0, step=0.5)
        else:
            weight_lbs = st.number_input(T["weight_lbs"], min_value=2.0, max_value=1100.0, value=154.0, step=1.0)
            weight_kg = weight_lbs * 0.453592

    with col2:
        if unit == T["unit_metric"]:
            height_m = st.number_input(T["height_m"], min_value=0.5, max_value=2.5, value=1.75, step=0.01)
        else:
            ft = st.number_input(T["height_ft"], min_value=1, max_value=8, value=5, step=1)
            inch = st.number_input(T["height_in"], min_value=0, max_value=11, value=9, step=1)
            height_m = (ft * 12 + inch) * 0.0254

    with st.expander(T["advanced"], expanded=True):
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            age = st.number_input(T["age"], min_value=10, max_value=120, value=25)
        with col_b:
            gender_opts = [T["male"], T["female"], T["no_say"]]
            gender = st.selectbox(T["gender"], gender_opts)
        with col_c:
            act_opts = [T["sedentary"], T["light"], T["moderate"], T["active"], T["very_active"]]
            activity = st.selectbox(T["activity"], act_opts)

    st.markdown("")
    calc_btn = st.button(T["calc_btn"])

    if calc_btn:
        if height_m < 0.5 or weight_kg < 1:
            st.error("Please enter valid weight and height values." if lang == "en" else "يرجى إدخال قيم صحيحة للوزن والطول.")
        else:
            bmi = calculate_bmi(weight_kg, height_m)
            category, css_class, planet = get_category(bmi)
            needle_pct = bmi_needle_percent(bmi)
            ideal_low, ideal_high = ideal_weight_range(height_m)
            motivation = random.choice(MOTIVATIONAL[lang][category])
            fun_fact = random.choice(FUN_FACTS[lang])
            cat_display = T["categories"][category]

            # Biological age
            bio_age = calculate_biological_age(bmi, age)
            age_diff = bio_age - age

            # Percentile
            pct = percentile_better_than(bmi, age)

            # TDEE
            tdee = None
            if gender in [T["male"], T["female"]]:
                height_cm = height_m * 100
                tdee = calories_tdee(weight_kg, height_cm, age, gender, activity)

            # Excess/deficit
            excess = weight_kg - ideal_high if weight_kg > ideal_high else 0
            deficit = ideal_low - weight_kg if weight_kg < ideal_low else 0

            # Save to history
            st.session_state.history.append({
                "bmi": round(bmi, 1),
                "category": category,
                "weight": round(weight_kg, 1),
                "height": round(height_m, 2),
            })
            st.session_state.streak += 1

            # ── Result card ──
            height_cm_disp = height_m * 100
            st.markdown(f"""
            <div class="glass-card bmi-display">
                <div class="planet-badge">{planet}</div>
                <div class="bmi-number {css_class}">{bmi:.1f}</div>
                <div class="bmi-label {css_class}">{cat_display}</div>
                <div class="bmi-bar-wrap" style="margin-top:24px;">
                    <div class="bmi-bar-track"></div>
                    <div class="bmi-bar-needle" style="left:{needle_pct:.1f}%"></div>
                </div>
                <div style="display:flex;justify-content:space-between;font-size:0.65rem;color:#94a3b8;margin-top:6px;">
                    <span>10</span><span>18.5</span><span>25</span><span>30</span><span>45</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # ── Metric pills ──
            st.markdown(f"""
            <div style="text-align:center;margin:8px 0 16px;">
                <span class="metric-pill">⚖️ {weight_kg:.1f} kg</span>
                <span class="metric-pill">📏 {height_cm_disp:.0f} cm</span>
                <span class="metric-pill">🎯 {T["ideal"]}: {ideal_low:.1f}–{ideal_high:.1f} kg</span>
                {"<span class='metric-pill'>🔥 " + str(int(tdee)) + " kcal</span>" if tdee else ""}
            </div>
            """, unsafe_allow_html=True)

            st.markdown("---")

            # ══════════════════
            # 1. BIOLOGICAL AGE
            # ══════════════════
            st.markdown(f'<div class="section-label">{T["bio_age_title"]}</div>', unsafe_allow_html=True)

            if age_diff < 0:
                bio_msg = f"{T['bio_age_msg_young']} <strong>{bio_age}</strong> 🎉"
                bio_color = "#16a34a"
                bio_emoji = "🟢"
            elif age_diff > 0:
                bio_msg = f"{T['bio_age_msg_old']} <strong>{bio_age}</strong> ⚠️"
                bio_color = "#dc2626"
                bio_emoji = "🔴"
            else:
                bio_msg = T["bio_age_equal"]
                bio_color = "#4f46e5"
                bio_emoji = "🟡"

            st.markdown(f"""
            <div class="bio-age-card">
                <div class="bio-age-number" style="color:{bio_color};">{bio_age}</div>
                <div style="font-size:0.95rem;margin-top:10px;color:#374151;">{bio_msg}</div>
                <div style="font-size:0.8rem;color:#94a3b8;margin-top:6px;">
                    {bio_emoji} {'عمرك الحقيقي' if lang=='ar' else 'Real age'}: {age} | {'عمرك البيولوجي' if lang=='ar' else 'Bio age'}: {bio_age}
                </div>
            </div>
            """, unsafe_allow_html=True)

            # ══════════════════
            # 2. BODY ANALYSIS REPORT
            # ══════════════════
            st.markdown("---")
            st.markdown(f'<div class="section-label">{T["body_report_title"]}</div>', unsafe_allow_html=True)

            # Visual body mass object comparison
            if excess > 0.3:
                obj_name = get_excess_object(excess, T)
                excess_label = T["excess_label"]
                st.markdown(f"""
                <div class="report-card" style="border-left:4px solid #f97316;">
                    <div style="font-size:1.1rem;font-weight:700;color:#f97316;margin-bottom:8px;">
                        ⚖️ {excess_label}: {excess:.1f} kg
                    </div>
                    <div style="font-size:0.9rem;color:#475569;line-height:1.7;">
                        {'وزنك الزائد يساوي تقريباً وزن' if lang=='ar' else 'Your excess weight is roughly equal to'} <strong style="color:#f97316;">{obj_name}</strong> 🤔
                    </div>
                    <div style="margin-top:14px;">
                        <div style="display:flex;align-items:center;gap:10px;">
                            <span style="font-size:0.8rem;color:#94a3b8;min-width:60px;">{'وزنك' if lang=='ar' else 'Current'}</span>
                            <div style="flex:1;height:10px;border-radius:999px;background:#e2e8f0;overflow:hidden;">
                                <div style="height:100%;width:{min(100, (weight_kg/ideal_high)*100):.0f}%;border-radius:999px;background:linear-gradient(90deg,#4ade80,#f97316);"></div>
                            </div>
                            <span style="font-size:0.8rem;color:#f97316;">{weight_kg:.1f}kg</span>
                        </div>
                        <div style="display:flex;align-items:center;gap:10px;margin-top:6px;">
                            <span style="font-size:0.8rem;color:#94a3b8;min-width:60px;">{'مثالي' if lang=='ar' else 'Ideal'}</span>
                            <div style="flex:1;height:10px;border-radius:999px;background:#e2e8f0;overflow:hidden;">
                                <div style="height:100%;width:100%;border-radius:999px;background:#4ade80;"></div>
                            </div>
                            <span style="font-size:0.8rem;color:#16a34a;">{ideal_high:.1f}kg</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            elif deficit > 0.3:
                obj_name = get_excess_object(deficit, T)
                deficit_label = T["deficit_label"]
                st.markdown(f"""
                <div class="report-card" style="border-left:4px solid #0ea5e9;">
                    <div style="font-size:1.1rem;font-weight:700;color:#0ea5e9;margin-bottom:8px;">
                        📉 {deficit_label}: {deficit:.1f} kg
                    </div>
                    <div style="font-size:0.9rem;color:#475569;line-height:1.7;">
                        {'تحتاج تزيد ما يعادل وزن' if lang=='ar' else 'You need to gain roughly the weight of'} <strong style="color:#0ea5e9;">{obj_name}</strong>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="report-card" style="border-left:4px solid #16a34a;">
                    <div style="font-size:1.1rem;font-weight:700;color:#16a34a;">
                        ✅ {'وزنك مثالي! جسمك في أفضل حالاته.' if lang=='ar' else 'Your weight is ideal! Your body is at its best.'}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            # Health indicators
            bmi_score = max(0, min(100, 100 - abs(bmi - 21.7) * 5))
            age_score = max(0, 100 - max(0, age_diff) * 8)

            indicators = [
                ("⚖️ BMI", f"{bmi:.1f}", bmi_score, "#4f46e5"),
                ("🧬 " + ("العمر البيولوجي" if lang == "ar" else "Bio Age"), f"{bio_age}", age_score, "#db2777"),
                ("🏃 " + ("اللياقة التقديرية" if lang == "ar" else "Est. Fitness"), f"{int(bmi_score)}%", bmi_score, "#16a34a"),
            ]

            st.markdown('<div class="report-card">', unsafe_allow_html=True)
            for label, val, score, color in indicators:
                st.markdown(f"""
                <div class="report-indicator">
                    <span style="font-weight:600;color:#374151;min-width:120px;">{label}</span>
                    <div class="indicator-bar">
                        <div class="indicator-fill" style="width:{score:.0f}%;background:{color};"></div>
                    </div>
                    <span style="font-weight:700;color:{color};min-width:50px;text-align:right;">{val}</span>
                </div>
                """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

            # ══════════════════
            # 3. COMPARISON
            # ══════════════════
            st.markdown("---")
            st.markdown(f'<div class="section-label">{T["comparison_title"]}</div>', unsafe_allow_html=True)

            st.markdown(f"""
            <div class="compare-badge">
                <div style="font-size:0.9rem;opacity:0.85;margin-bottom:6px;">{T["better_than"]}</div>
                <div class="compare-pct">{pct}%</div>
                <div style="font-size:0.85rem;opacity:0.85;margin-top:6px;">{T["of_people"]} 🏆</div>
                <div style="margin-top:16px;background:rgba(255,255,255,0.15);border-radius:999px;height:12px;overflow:hidden;">
                    <div style="width:{pct}%;height:100%;background:rgba(255,255,255,0.7);border-radius:999px;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # ══════════════════
            # SHARE CARD
            # ══════════════════
            st.markdown("---")
            st.markdown(f'<div class="section-label">{T["share_title"]}</div>', unsafe_allow_html=True)

            share_text = T["share_msg"].format(bmi=f"{bmi:.1f}", cat=cat_display, bio=bio_age, pct=pct)

            st.markdown(f"""
            <div class="share-card">
                <div style="font-size:1.5rem;margin-bottom:8px;">🤝</div>
                <div style="font-size:0.85rem;color:#374151;line-height:1.8;white-space:pre-line;">{share_text}</div>
            </div>
            """, unsafe_allow_html=True)

            st.code(share_text, language=None)
            st.caption("⬆️ " + ("انسخ النص أعلاه وشاركه مع أصدقائك!" if lang == "ar" else "Copy the text above and share with your friends!"))

            # ══════════════════
            # ROAD TO IDEAL
            # ══════════════════
            st.markdown("---")
            st.markdown(f'<div class="section-label">{T["road_title"]}</div>', unsafe_allow_html=True)

            if excess > 0.3:
                road_msg = f"🎯 {T['road_lose']} **{excess:.1f} {T['road_kg']}**"
                tips = [T["road_tip2"], T["road_tip3"], T["road_tip4"], T["road_tip5"]]
                if tdee:
                    deficit_cal = int(excess * 7700 / 90)
                    tips.append(f"🔥 {'قلل' if lang=='ar' else 'Cut'} ~{deficit_cal} kcal/{'يوم' if lang=='ar' else 'day'} {'للوصول خلال 3 أشهر' if lang=='ar' else 'to reach goal in ~3 months'}")
            elif deficit > 0.3:
                road_msg = f"📈 {T['road_gain']} **{deficit:.1f} {T['road_kg']}**"
                tips = [T["road_tip6"], T["road_tip7"], T["road_tip8"], T["road_tip1"]]
            else:
                road_msg = T["road_perfect"]
                tips = [T["road_tip1"], T["road_tip2"], T["road_tip4"]]

            st.markdown(f"""
            <div class="glass-card">
                <div style="font-size:1rem;font-weight:700;color:#4f46e5;margin-bottom:14px;">{road_msg}</div>
            """, unsafe_allow_html=True)
            for tip in tips:
                st.markdown(f'<div class="road-step"><span>{tip}</span></div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

            # ── Motivation ──
            st.markdown(f'<div class="fun-fact">💬 {motivation}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="fun-fact">{fun_fact}</div>', unsafe_allow_html=True)

            if category == "Normal":
                st.balloons()

            # ── WHO scale ──
            st.markdown(f'<div class="section-label" style="margin-top:20px;">{T["who_scale"]}</div>', unsafe_allow_html=True)
            scale_data = {
                "Severely Underweight": "< 16.0",
                "Underweight": "16 – 18.4",
                "Normal": "18.5 – 24.9",
                "Overweight": "25 – 29.9",
                "Obese Class I": "30 – 34.9",
                "Obese Class II": "35 – 39.9",
                "Obese Class III": "≥ 40",
            }
            for k, v in scale_data.items():
                is_current = k.lower() in category.lower() or (k == "Normal" and category == "Normal")
                bg = "background:rgba(79,70,229,0.08);border-radius:8px;padding:2px 8px;" if is_current else ""
                k_display = T["who_categories"][k]
                st.markdown(
                    f'<div style="display:flex;justify-content:space-between;font-size:0.78rem;padding:6px 0;border-bottom:1px solid rgba(0,0,0,0.04);">'
                    f'<span style="{bg}">{k_display}</span>'
                    f'<span style="color:#7c3aed;">{v}</span></div>',
                    unsafe_allow_html=True
                )

# ══════════════════════════════════════════════════════════════
# TAB 2 — HISTORY
# ══════════════════════════════════════════════════════════════
with tab2:
    st.markdown(f'<div class="section-label">{T["history_label"]}</div>', unsafe_allow_html=True)

    if not st.session_state.history:
        st.markdown(f"""
        <div class="glass-card" style="text-align:center;padding:48px 32px;">
            <div style="font-size:3rem;">📊</div>
            <div style="color:#94a3b8;font-size:0.85rem;margin-top:12px;white-space:pre-line;">
                {T["no_history"]}
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        bmi_values = [h["bmi"] for h in st.session_state.history]
        if len(bmi_values) > 1:
            st.markdown(f'<div class="section-label">{T["trend_label"]}</div>', unsafe_allow_html=True)
            import pandas as pd
            df = pd.DataFrame({"BMI": bmi_values})
            st.line_chart(df, color="#7c3aed", height=180)

        st.markdown(f'<div class="section-label">{T["entries_label"]}</div>', unsafe_allow_html=True)
        cat_colors = {"Underweight": "#0ea5e9", "Normal": "#16a34a", "Overweight": "#d97706", "Obese": "#dc2626"}
        for i, h in enumerate(reversed(st.session_state.history), 1):
            color = cat_colors.get(h["category"], "#94a3b8")
            cat_disp = T["categories"].get(h["category"], h["category"])
            st.markdown(
                f'<div class="history-row">'
                f'<span>#{len(st.session_state.history) - i + 1}</span>'
                f'<span style="color:{color};font-weight:700;">{h["bmi"]}</span>'
                f'<span style="color:{color};">{cat_disp}</span>'
                f'<span>{h["weight"]} kg / {h["height"]} m</span>'
                f'</div>',
                unsafe_allow_html=True
            )

        st.markdown("")
        if st.button(T["clear_history"]):
            st.session_state.history = []
            st.session_state.streak = 0
            st.rerun()

        streak = st.session_state.streak
        st.markdown(f"""
        <div class="glass-card" style="text-align:center;padding:20px;">
            <div style="font-size:2rem;">🔥</div>
            <div style="font-size:0.8rem;color:#7c3aed;margin-top:4px;">
                {streak} {T["session_calc"]}
            </div>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# TAB 3 — ABOUT
# ══════════════════════════════════════════════════════════════
with tab3:
    st.markdown(f"""
    <div class="glass-card">
        <div class="section-label">{T["about_title"]}</div>
        <p style="font-size:0.9rem;line-height:1.8;color:#475569;">{T["about_body"]}</p>
        <div style="background:rgba(79,70,229,0.08);border-radius:12px;padding:16px;text-align:center;font-size:1.1rem;margin:14px 0;color:#4f46e5;font-weight:600;">
            {T["formula"]}
        </div>
    </div>

    <div class="glass-card">
        <div class="section-label">{T["limits_title"]}</div>
        <p style="font-size:0.88rem;line-height:1.9;color:#475569;white-space:pre-line;">{T["limits_body"]}</p>
    </div>

    <div class="glass-card">
        <div class="section-label">{T["better_title"]}</div>
        <p style="font-size:0.88rem;line-height:1.9;color:#475569;white-space:pre-line;">{T["better_body"]}</p>
    </div>
    """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="text-align:center;margin-top:48px;font-size:0.65rem;color:#94a3b8;letter-spacing:2px;">
    {T["footer"]}
</div>
""", unsafe_allow_html=True)
