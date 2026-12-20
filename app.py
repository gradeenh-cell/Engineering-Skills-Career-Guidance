import streamlit as st
from utils import calculate_skills, get_best_skill, get_weak_skill, recommend_jobs
from pdf_generator import create_pdf
from job_search import build_job_search_links
import os
import base64
from question_selector import select_questions
import importlib
from development_plan_pdf import create_development_plan_pdf
# ===========================
# إعداد الصفحة
# ===========================

st.set_page_config(
    page_title="Engineering Skills & Career Guidance",
    page_icon="⚙️",
    layout="centered"
)

# ===========================
# تحميل CSS
# ===========================

try:
    with open("style.css", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )
except FileNotFoundError:
    pass

# ===========================
# خلفية التطبيق
# ===========================

image_path = os.path.join(
    os.path.dirname(__file__),
    "engineering_background.png"
)

with open(image_path, "rb") as f:
    encoded = base64.b64encode(f.read()).decode()

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    </style>
    """,
    unsafe_allow_html=True
)


# ===========================
# Session State
# ===========================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "student_name" not in st.session_state:
    st.session_state.student_name = ""

if "question_index" not in st.session_state:
    st.session_state.question_index = 0

if "answers" not in st.session_state:
    st.session_state.answers = []


# ===========================
# الصفحة الرئيسية
# ===========================

if st.session_state.page == "home":

    st.markdown(
        "<h1 style='text-align: center; color: #666666; background: transparent;'>Engineering Skills & Career Guidance</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div style='text-align: center; direction: rtl; font-size: 20px; color: #7a7a7a; background: transparent;'>اكتشف نقاط قوتك، طور مهاراتك، واستكشف مسارك المهني المستقبلي</div>",
        unsafe_allow_html=True
    )
    

    st.markdown(
        "<h3 style='text-align: center; direction: rtl; color: #666666; background: transparent;'>ابدأ رحلتك في قياس المهارات والإرشاد المهني</h3>",
        unsafe_allow_html=True
    )

    # ===========================
    # اسم الطالب
    # ===========================

    name = st.text_input(
        "اسم الطالب",
        placeholder="أدخل اسمك"
    )

    st.divider()

    # ===========================
    # اختيار التخصص
    # ===========================

    st.markdown("""
    <style>
    div[data-testid="stRadio"] label {
        font-size: 22px !important;
    }
    div[data-testid="stRadio"] label p {
        font-size: 22px !important;
    }
    </style>
    """, unsafe_allow_html=True)
    

    st.subheader("اختر التخصص")

    st.caption(
        "اختر التخصص الذي ترغب في تقييم مهاراتك فيه، ليتم قياس مهاراتك وفق متطلبات هذا التخصص وعرض المسارات المهنية المناسبة لك."
    )

    selected_major = st.radio(
        "",
        [
            "الهندسة الميكانيكية",
            "الهندسة الكهربائية",
            "هندسة تكنولوجيا المركبات"
        ]
    )

    st.divider()


    # ===========================
    # اختيار عدد الأسئلة
    # ===========================

    st.subheader("اختر عدد الأسئلة")

    st.caption(
        "اختر عدد الأسئلة المناسب، وكلما زاد عدد الأسئلة كانت نتائج التقييم أكثر دقة وشمولية."
    )

    question_count = st.radio(
        "",
        [
            "🟢 تقييم سريع (30 سؤالًا)",
            "🔵 تقييم قياسي (60 سؤالًا) ",
            "🟣 تقييم شامل (100 سؤالًا)"
        ]
    )

    if st.button("ابدأ التقييم", key="start_button"):

        if name.strip() == "":
            st.warning("يرجى إدخال اسم الطالب")

        else:

            st.session_state.student_name = name
            st.session_state.selected_major = selected_major
            # ===========================
            # تحميل ملفات التخصص
            # ===========================

            if selected_major == "الهندسة الميكانيكية":
                module_name = "mechanical"

            elif selected_major == "الهندسة الكهربائية":
                module_name = "electrical"

            else:
                module_name = "automotive"

            questions_module = importlib.import_module(f"questions.{module_name}")
            jobs_module = importlib.import_module(f"jobs.{module_name}")

            if module_name == "mechanical":
                skill_mapping_module = importlib.import_module("jobs.skill_mapping")
            else:
                skill_mapping_module = importlib.import_module(
                    f"jobs.{module_name}skill_mapping"
    )


            st.session_state.questions = questions_module.questions
            st.session_state.skill_names = questions_module.skill_names
            st.session_state.jobs = jobs_module.jobs
            st.session_state.skill_jobs = skill_mapping_module.skill_jobs
            st.session_state.question_count = question_count
            
            if "30" in question_count:
                selected_count = 30

            elif "60" in question_count:
                selected_count = 60

            else:
                selected_count = 100
           
            st.session_state.selected_questions = select_questions(
                 st.session_state.questions,
                 selected_count
            )


            st.session_state.page = "intro_assessment"
            st.session_state.question_index = 0
            st.session_state.answers = []

            st.rerun()


# ===========================
# مقدمة قبل التقييم
# ===========================

if st.session_state.page == "intro_assessment":

    st.markdown(
        "<div style='text-align: center; direction: rtl; font-size: 28px; font-weight: 700;'>قبل أن نبدأ</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div style='text-align: center; direction: rtl; font-size: 20px; color: #FFFFFF; line-height: 1.8;'>
            هذا ليس امتحانًا ولا توجد عليه علامات.<br>
            الهدف منه مساعدتك في تقييم مهاراتك واكتشاف نقاط قوتك ومجالات التطوير.<br>
            كلما أجبت بصدق وبدقة، كانت النتيجة أقرب إلى واقعك وأفضل في توجيهك المهني.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        if st.button("✅ فهمت، لنبدأ", use_container_width=True):
            st.session_state.page = "question"
            st.rerun()

# ===========================
# صفحة الأسئلة
# ===========================

elif st.session_state.page == "question":

    index = st.session_state.question_index

    q = st.session_state.selected_questions[index]

    st.title(
        f"السؤال {index + 1} من {len(st.session_state.selected_questions)}"
    )

    st.progress(
        (index + 1) / len(st.session_state.selected_questions)
    )

    st.markdown(
        f"<div style='font-size: 22px; font-weight: 600; text-align: right;'>"
        f"{q['question']}</div>",
        unsafe_allow_html=True
    )

    st.markdown("""
    <style>
    div[data-testid="stRadio"] label {
        font-size: 20px !important;
    }
    div[data-testid="stRadio"] label p {
        font-size: 20px !important;
    }
    </style>
    """, unsafe_allow_html=True)


    options = [
        option["text"]
        for option in q["options"]
    ]


    answer = st.radio(
        "",
        options,
        index=None,
        key=f"question_{index}",
        label_visibility="collapsed"
    )


    if st.button(
        "التالي ➜",
        key=f"next_{index}"
    ):


        if answer is None:

            st.warning(
                "يرجى اختيار إجابة"
            )

        else:

            score = next(
                option["score"]
                for option in q["options"]
                if option["text"] == answer
            )


            if len(st.session_state.answers) <= index:

                st.session_state.answers.append(score)

            else:

                st.session_state.answers[index] = score



            if index < len(st.session_state.selected_questions) - 1:

                st.session_state.question_index += 1
                st.rerun()

            else:

                st.session_state.page = "result"
                st.rerun()

# ===========================
# صفحة النتيجة
# ===========================

elif st.session_state.page == "result":

    st.title("🎉 ملفك المهاري")

    st.write(f"الطالب: {st.session_state.student_name}")

    # حساب المهارات
    results = calculate_skills(
        st.session_state.selected_questions,
        st.session_state.answers,
        st.session_state.skill_names
    )

    # ===========================
    # تحليل المهارات
    # ===========================

    st.subheader("🎯 تحليل المهارات")

    # ترتيب المهارات من الأعلى إلى الأقل
    sorted_skills = sorted(
        results.values(),
        key=lambda x: x["percentage"],
        reverse=True
    )

    # ===========================
    # أعلى 3 مهارات
    # ===========================

    st.write("### ✅ أبرز نقاط القوة")

    for skill in sorted_skills[:3]:
        st.success(
            f"{skill['name']} : {skill['percentage']}%"
        )

    # ===========================
    # أقل 4 مهارات
    # ===========================

    st.write("### ⚠️ المهارات الأكثر حاجة للتطوير")

    for skill in sorted_skills[-4:]:
        st.warning(
            f"{skill['name']} : {skill['percentage']}%"
        )

    # ===========================
    # أبرز نقطة قوة
    # ===========================

    best = get_best_skill(results)

    st.subheader("🌟 أبرز نقطة قوة لديك")

    st.success(
        f"{results[best]['name']} ({results[best]['percentage']}%)"
    )

    # ===========================
    # المسارات المهنية
    # ===========================

    st.subheader("💼 المسارات المهنية المقترحة")

    st.info(
        "تمثل المسارات التالية أفضل الخيارات التي تتوافق مع مهاراتك الحالية. يمكنك استكشاف فرص العمل المتاحة في الأردن والتعرف على متطلبات سوق العمل لكل مسار."
    )

    job_results = recommend_jobs(
    results,
    st.session_state.jobs,
    st.session_state.skill_jobs
)
    st.session_state.job_results = job_results

    medals = ["🥇", "🥈", "🥉", "🏅"]

    for index, job in enumerate(job_results[:4]):

        medal = medals[index]

        st.markdown(
            f"""
    <div dir="rtl" style="
    border:1px solid rgba(255,255,255,0.35);
    border-radius:15px;
    padding:18px;
    margin-bottom:10px;
    background-color:rgba(10,10,20,0.65);
    color:white;">

    <h4 style="margin:0;color:white;">
    {medal} {job['name']}
    </h4>

    <p style="margin-top:12px;color:white;">
    <b>سبب الترشيح:</b><br>
    تم اقتراح هذا المسار بناءً على أعلى مهاراتك التي ظهرت في التقييم.
    </p>

    <p style="margin-top:10px;color:#EAEAEA;line-height:1.8;">
    {job['description']}
    </p>

    </div>
    """,
            unsafe_allow_html=True
        )

    # ===========================
    # البحث عن فرص العمل
    # ===========================

    st.subheader("🔎 استكشاف فرص العمل")

    st.write(
        "اختر منصة البحث لاستكشاف فرص العمل المرتبطة بجميع المسارات المهنية المقترحة لك في الأردن."
    )

    search_links = build_job_search_links(job_results)

    if search_links:

        col1, col2 = st.columns(2)

        with col1:
            st.link_button(
                "🔵 LinkedIn",
                search_links["LinkedIn"],
                use_container_width=True
            )

        with col2:
            st.link_button(
                "🏠 Bayt",
                search_links["Bayt"],
                use_container_width=True
            )


    else:
        st.info("لا توجد مسارات مهنية لإنشاء روابط البحث.")
    
    # ===========================
    # خطة تطوير المهارات
    # ===========================

    st.subheader("📝 الخطوة التالية")

    st.write(
        "بعد التعرف على المهارات التي تحتاج إلى تطوير، "
        "قم بإعداد خطة تطوير شخصية باستخدام النموذج المعتمد."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.link_button(
            "📝 إعداد خطة تطوير المهارات",
            "https://docs.google.com/document/d/1LpnP2-WMC1exztCRu9LigEG_sVHX0n9m/edit?usp=sharing&ouid=108270432349666478536&rtpof=true&sd=true",
            use_container_width=True
        )

    with col2:

        if st.button(
            "🧭 إنشاء خطة التطوير الشخصية",
            key="development_plan_button",
            use_container_width=True
        ):

            pdf_file = create_development_plan_pdf(
                "development_plan.pdf",
                st.session_state.student_name,
                st.session_state.selected_major,
                results
            )

            with open(pdf_file, "rb") as file:

                st.download_button(
                    label="⬇️ تحميل خطة التطوير الشخصية",
                    data=file,
                    file_name=f"خطة_التطوير_{st.session_state.student_name}.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

    # ===========================
    # تقرير PDF
    # ===========================

    st.subheader("📄 تقرير النتائج")
    

    if st.button(
        "إنشاء تقرير PDF",
        key="create_pdf_button"
    ):

        pdf_file = create_pdf(
            "student_report.pdf",
            st.session_state.student_name,
            {
                data["name"]: round(data["percentage"] / 5)
                for data in results.values()
            },
            job_results,
            st.session_state.selected_major,
            st.session_state.question_count
        )

        with open(pdf_file, "rb") as file:

            st.download_button(
                label="⬇️ تحميل التقرير",
                data=file,
                file_name=f"تقرير_{st.session_state.student_name}.pdf",
                mime="application/pdf"
            )

        st.divider()

        if st.button(
            "🔄 إعادة الاختبار",
            key="restart_button"
        ):

            st.session_state.page = "home"
            st.session_state.question_index = 0
            st.session_state.answers = []
            st.session_state.student_name = ""

            st.rerun()