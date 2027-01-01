import math
import streamlit as st
st.set_page_config(page_title="TRIOS")
#1 LANGUAGE SELECTION BUTTONS
lang_choice=st.radio("Language / Langue / اللغة" , ["English" , "Français", "العربية"], horizontal=True)
lang_map={"English" : "en" , "Français" : "fr" , "العربية" : "ar"}
lang=lang_map[lang_choice]
if lang=="ar":
  st.markdown('<style>html, body, .stApp, [data-testid="stAppViewContainer"] {direction: rtl ; text-align: right; } [data-testid="stSlider"], [data-testid="stSlider"] div {direction: ltr !important:} </style>', unsafe_allow_html=True)
#2 TEXT DICTIONARY
ui={
  "en" : {
    "title" : "TRIOS: Trilingual Orbital Habitat Simulator",
    "r_label" : "Station Radius (meters)",
    "v_label" : "Rim Spin Speed (m/s)",
    "grav" : "Artificial Gravity",
    "rpm" : "Spin Rate (RPM)",
    "safe" : "STATUS: SAFE FOR CREW (Optimal 1g and Low Coriolis)",
    "danger": "WARNING: UNSAFE GRAVITY OR CORIOLIS DIZZINESS HAZARD!"
  },
      "fr": {
        "title": "TRIOS : Simulateur d'Habitat Orbital Trilingue",
        "r_label": "Rayon de la station (mètres)",
        "v_label": "Vitesse de rotation (m/s)",
        "grav": "Gravité artificielle",
        "rpm": "Vitesse (tr/min)",
        "safe": "STATUT : SÛR POUR L'ÉQUIPAGE (1g optimal et faible Coriolis)",
        "danger": "ALERTE : GRAVITÉ DANGEREUSE OU RISQUE DE CORIOLIS !"
    },
    "ar": {
        "title": "TRIOS: محاكي المحطة المدارية ثلاثي اللغات",
        "r_label": "نصف قطر المحطة (متر)",
        "v_label": "سرعة دوران الحافة (متر/ثانية)",
        "grav": "الجاذبية الاصطناعية",
        "rpm": "معدل الدوران (دورة/دقيقة)",
        "safe": "الحالة: آمنة للطاقم (جاذبية مثالية 1g)",
        "danger": "تحذير: جاذبية غير آمنة أو خطر دوار كوريوليس!"
    }
}
st.title(ui[lang]["title"])
#3 INTERACTIVE SLIDERS
r=st.slider(ui[lang]["r_label"],min_value=210, max_value=1000, value=500, step=10)
v=st.slider(ui[lang]["v_label"],min_value=10, max_value=120, value=70, step=1)

#4 AP PHYSICS 1 ENGINE
a_c=(v**2)/r
period=(2*math.pi*r)/v
rpm=60/period

#5 DISPLAY METRICS AND SAFETY ALERT
va="\u2066" + f"{round(a_c,2)} m/s\u00b2 ({round(a_c/9.8,2)} g)" + "\u2069"
vr="\u2066" + f"{round(rpm,2)} RPM" + "\u2069"
st.metric(ui[lang]["grav"], va)
st.metric(ui[lang]["rpm"], vr)
if 8.8<=a_c<=10.8 and rpm<=2.0:
  st.success(ui[lang]["safe"])
else:
  st.error(ui[lang]["danger"])        
st.markdown("---")
st.markdown("![Hits](https://hits.sh/trios-simulator-e7ztamr28mptnbmnemxzjb.streamlit.app/.svg)")
