import streamlit as st

# إعدادات الصفحة
st.set_page_config(page_title="ZAKARIYAE EL MAHJOUBI", page_icon="🌍", layout="centered")

# القائمة الجانبية للتنقل
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/684/684908.png", width=100)
    st.title("القائمة الرئيسية")
    page = st.radio("انتقل إلى:", ["الرئيسية (Accueil)", "هيدرولوجيا (Hydrologie)", "مخاطر طبيعية (Risques)"])
    st.info("تطبيق خاص بالجغرافيا ونظم المعلومات الجغرافية")

# صفحة الاستقبال
if page == "الرئيسية (Accueil)":
    st.title("ZAKARIYAE EL MAHJOUBI 🗺️")
    st.subheader("Géographe — Télédétection, SIG, Hydrologie.")
    st.write("---")
    st.success("مرحباً بك! هذا التطبيق يستعرض أعمالي في مجال الجغرافيا والتهيئة.")
    st.write("👈 استخدم القائمة الجانبية للتنقل بين الأقسام.")

# صفحة الهيدرولوجيا
elif page == "هيدرولوجيا (Hydrologie)":
    st.title("🌊 Hydrologie")
    st.write("أبحاث ودراسات حول الموارد المائية.")
    # مثال لإضافة خريطة مستقبلاً
    st.write("يمكننا لاحقاً إضافة خرائط الأحواض المائية هنا.")

# صفحة المخاطر
elif page == "مخاطر طبيعية (Risques)":
    st.title("⚠️ Risques Naturels")
    st.write("تحليل المخاطر الطبيعية: فيضانات، تعرية التربة، والتصحر.")
