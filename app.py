import streamlit as st
from utils import calculate_skills, get_best_skill, get_weak_skill, recommend_jobs
from pdf_generator import create_pdf
from job_search import build_job_search_links
import os
import base64
from question_selector import select_questions
import importlib
from development_plan_pdf import create_development_plan_pdf
import re
from pathlib import Path
import tempfile
# ===========================
# إعداد الصفحة
# ===========================
st.set_page_config(
    page_title="Engineering Skills & Career Guidance",
    page_icon="⚙️",
    layout="centered",
    initial_sidebar_state="collapsed",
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
    "<h1 style='text-align: center; color: #666666; background: transparent; font-size: 20px; margin-top: 30px;'>Engineering Skills & Career Guidance</h1>",
    unsafe_allow_html=True
    )
    

    st.markdown(
        "<div style='text-align: center; direction: rtl; font-size: 16px; color: #7a7a7a; background: transparent; font-weight: bold;'>اكتشف نقاط قوتك، طور مهاراتك، واستكشف مسارك المهني المستقبلي</div>",
        unsafe_allow_html=True
    )
    

    st.markdown(
    "<h3 style='text-align: center; direction: rtl; color: #666666; background: transparent; font-size: 15px;'>ابدأ رحلتك في قياس المهارات والإرشاد المهني</h3>",
    unsafe_allow_html=True
)
    

    # ===========================
    # اسم الطالب
    # ===========================


    st.markdown("""
    <style>

    /* مربع إدخال اسم الطالب */
    div[data-testid="stTextInput"] input {
        font-size: 16px !important;
        height: 32px !important;
        text-align: center;
    }

    /* نص placeholder */
    div[data-testid="stTextInput"] input::placeholder {
        font-size: 12px !important;
    }

    </style>
    """, unsafe_allow_html=True)


    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        name = st.text_input(
            "",
            placeholder="أدخل اسمك",
            label_visibility="collapsed"
        )


    st.markdown(
        """
        <hr style="
            margin: 5px 0px;
            border: 0;
            border-top: 1px solid rgba(120,120,120,0.3);
        ">
        """,
        unsafe_allow_html=True
    )

    
    # ===========================
    # اختيار التخصص
    # ===========================

    st.markdown("""
    <style>

    /* حجم خيارات التخصص */
    div[data-testid="stRadio"] label {
        font-size: 17px !important;
    }

    div[data-testid="stRadio"] label p {
        font-size: 17px !important;
    }

    </style>
    """, unsafe_allow_html=True)


    st.markdown(
        "<h3 style='text-align: right; direction: rtl; color: #666666; font-size: 18px;'>اختر التخصص</h3>",
        unsafe_allow_html=True
)

    st.markdown(
        """
        <div style='text-align: center; direction: rtl; font-size: 16px; color: #7a7a7a; background: transparent; font-weight: bold;'>
        اختر التخصص الذي ترغب في تقييم مهاراتك فيه، ليتم قياس مهاراتك وفق متطلبات هذا التخصص وعرض المسارات المهنية المناسبة لك.
        </div>
        """,
        unsafe_allow_html=True
    )

    selected_major = st.radio(
        "",
        [
            "الهندسة الميكانيكية",
            "الهندسة الكهربائية",
            "هندسة تكنولوجيا المركبات"
        ]
    )

    st.markdown(
        """
        <hr style="
            margin: 5px 0px;
            border: 0;
            border-top: 1px solid rgba(120,120,120,0.3);
        ">
        """,
        unsafe_allow_html=True
    )

    # ===========================
    # اختيار عدد الأسئلة
    # ===========================

    st.markdown(
        """
        <h3 style="
            text-align: right;
            direction: rtl;
            color: #666666;
            font-size: 18px;
            margin-bottom: 5px;
        ">
        اختر عدد الأسئلة
        </h3>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div style='
            text-align: center;
            direction: rtl;
            font-size: 16px;
            color: #7a7a7a;
            background: transparent;
            padding-right: 5px;
            font-weight: bold;
        '>
        اختر عدد الأسئلة المناسب، وكلما زاد عدد الأسئلة كانت نتائج التقييم أكثر دقة وشمولية.
        </div>
        """,
        unsafe_allow_html=True
    )

    question_count = st.radio(
        "",
        [
            "🟢 تقييم سريع (30 سؤالاً)",
            "🔵 تقييم قياسي (60 سؤالاً)",
            "🟣 تقييم شامل (100 سؤالاً)"
        ]
    )

    st.markdown("""
    <style>

    /* زر ابدأ التقييم */
    .st-key-start_button button {
        height: 32px !important;
    }

    .st-key-start_button button p {
        font-size: 13px !important;
        font-weight: 700 !important;
    }

    </style>
    """, unsafe_allow_html=True)


    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        start = st.button(
            "ابدأ التقييم",
            key="start_button",
            use_container_width=True
        )

    if start:

        if name.strip() == "":
            st.markdown(
                """
                <div style="
                    background-color: rgba(0,0,0,0.75);
                    border-radius: 8px;
                    padding: 12px;
                    color: white;
                    text-align: center;
                    direction: rtl;
                    font-size: 15px;
                    font-weight: bold;
                ">
                    يرجى إدخال اسم الطالب
                </div>
                """,
                unsafe_allow_html=True
            )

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
        """
        <div style="
            text-align: center;
            direction: rtl;
            font-size: 28px;
            font-weight: 700;
            margin-top: 40px;
        ">
        قبل أن نبدأ
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div style='text-align: center; direction: rtl; font-size: 30px; color: #FFFFFF; line-height: 1.8;'>
            هذا ليس امتحاناً ولا توجد عليه علامات.<br>
            الهدف منه مساعدتك في تقييم مهاراتك واكتشاف نقاط قوتك ومجالات التطوير.<br>
            كلما أجبت بصدق ودقة، كانت النتيجة أقرب إلى واقعك وأفضل في توجيهك المهني.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("""
    <style>

    /* تكبير زر "فهمت، لنبدأ" فقط */
    div.stButton > button {
        height: 65px !important;
    }

    div.stButton > button p {
        font-size: 22px !important;
        font-weight: 700 !important;
    }

    </style>
    """, unsafe_allow_html=True)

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
        f"""
        <div style="
            font-size:clamp(22px, 2vw, 30px);
            font-weight:700;
            text-align:right;
            line-height:1.8;
            padding:15px 5px;
        ">
            {q['question']}
        </div>
        """,
        unsafe_allow_html=True
    )   

    st.markdown("""
    <style>

    div[data-testid="stRadio"] label {
        font-size: clamp(16px, 1.5vw, 23px) !important;
        padding: 8px 0;
    }

    div[data-testid="stRadio"] label p {
        font-size: clamp(16px, 1.5vw, 23px) !important;
        line-height: 1.8 !important;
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

    st.markdown("""
    <style>

    div.stButton > button {
        width: 180px !important;
        height: 55px !important;
        border-radius: 12px !important;
    }

    div.stButton > button p {
        font-size: 20px !important;
        font-weight: 700 !important;
    }

    </style>
    """, unsafe_allow_html=True)

    if st.button(
        "➜ التالـي",
        key=f"next_{index}",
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

    st.markdown(
            f"""
            <div style="
                text-align:right;
                direction:rtl;
                font-size:22px;
                font-weight:600;
                color:white;
                margin-top:50px;
                margin-bottom:20px;
            ">
                🧑‍🔧 الطالب: <span style="color:#4FC3F7;">{st.session_state.student_name}</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
    """
        <h2 style="
            text-align:center;
            direction:rtl;
            color:white;
            font-size:28px;
            margin-bottom:10px;
        ">
        🎉 ملفك المهاري
        </h2>
        """,
        unsafe_allow_html=True
    )

    
    # حساب المهارات
    results = calculate_skills(
        st.session_state.selected_questions,
        st.session_state.answers,
        st.session_state.skill_names
    )

    # ===========================
    # تحليل المهارات
    # ===========================

    st.markdown(
        """
        <h3 style="
            text-align:right;
            direction:rtl;
            color:white;
            font-size:20px;
        ">
        🎯 تحليل المهارات
        </h3>
        """,
        unsafe_allow_html=True
    )

    # ترتيب المهارات من الأعلى إلى الأقل
    sorted_skills = sorted(
        results.values(),
        key=lambda x: x["percentage"],
        reverse=True
    )

    # ===========================
    # أعلى 3 مهارات
    # ===========================

    def fix_mixed_text(text):
        return re.sub(
            r'([A-Za-z0-9+\-/.]+)',
            lambda m: f'<span dir="ltr">{m.group(0)}</span>',
            text
        )

    st.markdown(
        """
        <h3 style="
            text-align:right;
            direction:rtl;
            color:white;
            font-size:18px;
            margin-bottom:10px;
        ">
        ✅ أبرز نقاط القوة
        </h3>
        """,
        unsafe_allow_html=True
    )

    for skill in sorted_skills[:3]:
        skill_name = fix_mixed_text(skill["name"])
        st.markdown(
            f"""
            <div style="
                background-color: rgba(25,60,120,0.85);
                border: 1px solid rgba(255,255,255,0.25);
                border-radius: 12px;
                 width: 100%;
                margin: 0 auto 8px auto;
                padding: 10px;
                color: white;
                text-align: center;
                direction: rtl;
                font-size: 18px;
                font-weight: 600;
            ">
                {skill_name} |🎯 %{skill['percentage']}
            </div>
            """,
            unsafe_allow_html=True
        )

    # ===========================
    # أقل 4 مهارات
    # ===========================

    st.markdown(
        """
        <h3 style="
            text-align:right;
            direction:rtl;
            color:white;
            font-size:18px;
            margin-bottom:10px;
        ">
        ⚠️ المهارات الأكثر حاجة للتطوير
        </h3>
        """,
        unsafe_allow_html=True
    )

    for skill in sorted_skills[-4:]:

        skill_name = fix_mixed_text(skill["name"])

        st.markdown(
            f"""
            <div style="
                background-color: rgba(120,70,20,0.85);
                border: 1px solid rgba(255,255,255,0.25);
                border-radius: 12px;
                width: 100%;
                margin: 0 auto 8px auto;
                padding: 10px;
                color: white;
                text-align: center;
                direction: rtl;
                font-size: 18px;
                font-weight: 600;
            ">
                {skill_name} |🎯 %{skill['percentage']}
            </div>
            """,
            unsafe_allow_html=True
        )

    # ===========================
    # أبرز نقطة قوة
    # ===========================

    best = get_best_skill(results)

    st.markdown("""
    <style>

    h3 {
        font-size: 18px !important;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        """
        <h3 style="text-align: center; color: white; direction: rtl; margin: 14px 0 8px 0;">
            🏆 أبرز نقاط القوة
        </h3>
        """,
        unsafe_allow_html=True
    )

    best_name = fix_mixed_text(results[best]["name"])

    st.markdown(
        f"""
        <div style="
            background-color: rgba(25,90,40,0.85);
            border: 1px solid rgba(255,255,255,0.25);
            border-radius: 12px;
            width: 100%;
            margin: 0 auto 8px auto;
            padding: 10px;
            color: white;
            text-align: center;
            direction: rtl;
            font-size: 18px;
            font-weight: 600;
        ">
            {best_name} |🎯 %{results[best]['percentage']}
        </div>
        """,
        unsafe_allow_html=True
    )

    # ===========================
    # المسارات المهنية
    # ===========================

    st.subheader("💼 المسارات المهنية المقترحة")

    st.markdown(
        """
        <div style="
            background-color: rgba(20,80,150,0.30);
            border: 1px solid rgba(120,180,255,0.45);
            border-radius: 12px;
            padding: 12px;
            margin-bottom: 12px;
            color: white;
            text-align: center;
            direction: rtl;
            font-size: 16px;
            font-weight: bold;
            line-height: 1.6;
        ">
            تمثل المسارات التالية أفضل الخيارات التي تتوافق مع مهاراتك الحالية.
            يمكنك استكشاف فرص العمل المتاحة في الأردن والتعرف على متطلبات سوق العمل لكل مسار.
        </div>
        """,
        unsafe_allow_html=True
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
    padding:10px;
    margin-bottom:8px;
    background-color:rgba(10,10,20,0.65);
    color:white;">

    <h4 style="
        margin:0;
        color:white;
        text-align:center;
        font-size:20px;
        font-weight:bold;
    ">
    {medal} {job['name']}
    </h4>

    <p style="
        margin-top:12px;
        color:white;
        font-size:16px;
        line-height:1.5;
    ">
   <b>💡 سبب الترشيح:</b><br>
    تم اقتراح هذا المسار بناءً على أعلى مهاراتك التي ظهرت في التقييم.
    </p>

    <p style="
        margin-top:10px;
        color:#EAEAEA;
        line-height:1.5;
        font-size:16px;
    ">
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

    st.markdown(
        """
        <div style="
            background-color: rgba(20,80,150,0.25);
            border: 1px solid rgba(120,180,255,0.35);
            border-radius: 12px;
            padding: 10px;
            margin-bottom: 12px;
            color:white;
            text-align:center;
            direction:rtl;
            font-size:16px;
            font-weight:bold;
            line-height:1.5;
        ">
            اختر منصة البحث لاستكشاف فرص العمل المرتبطة بجميع المسارات المهنية المقترحة لك في الأردن.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("""
    <style>

    div[data-testid="stLinkButton"] a {
        height: 40px !important;
        border-radius: 12px !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }

    div[data-testid="stLinkButton"] a p {
        font-size: 16px !important;
        font-weight: bold !important;
    }

    </style>
    """, unsafe_allow_html=True)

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

    st.markdown(
        """
        <div style="
            background-color: rgba(20,80,150,0.25);
            border: 1px solid rgba(120,180,255,0.35);
            border-radius: 12px;
            padding: 10px;
            margin-bottom: 12px;
            color:white;
            text-align:center;
            direction:rtl;
            font-size:16px;
            font-weight:bold;
            line-height:1.5;
        ">
            بعد التعرف على المهارات التي تحتاج إلى تطوير،
            قم بإعداد خطة تطوير شخصية باستخدام النموذج المعتمد.
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        template_path = os.path.join(
            "Templates",
            "نموذج خطة تحسين المهارات.docx"
        )
        if os.path.exists(template_path):
            with open(template_path, "rb") as f:
                template_bytes = f.read()

            st.download_button(
                label="📝 تحميل نموذج خطة تطوير المهارات",
                data=template_bytes,
                file_name="نموذج خطة تحسين المهارات.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                use_container_width=True
            )
        else:
            st.warning("⚠️ نموذج خطة تحسين المهارات غير متوفر حالياً.")

    with col2:
        if st.button(
            "🧭 إنشاء خطة التطوير الشخصية",
            key="development_plan_button",
            use_container_width=True
        ):
            safe_name = "".join(
                c for c in str(st.session_state.student_name)
                if c.isalnum() or c in (" ", "_", "-")
            ).strip() or "student"

            pdf_path = os.path.join(
                tempfile.gettempdir(),
                f"خطة_التطوير_{safe_name}.pdf"
            )

            pdf_file = create_development_plan_pdf(
                pdf_path,
                st.session_state.student_name,
                st.session_state.selected_major,
                results
            )

            with open(pdf_file, "rb") as f:
                plan_bytes = f.read()

            st.session_state["generated_plan_bytes"] = plan_bytes
            st.session_state["generated_plan_name"] = f"خطة_التطوير_{safe_name}.pdf"
            st.success("✅ تم إنشاء خطة التطوير بنجاح.")

        if "generated_plan_bytes" in st.session_state:
            st.download_button(
                label="⬇️ تحميل خطة التطوير PDF",
                data=st.session_state["generated_plan_bytes"],
                file_name=st.session_state.get("generated_plan_name", "development_plan.pdf"),
                mime="application/pdf",
                use_container_width=True
            )
    # ===========================
    # تقرير PDF
    # ===========================

    st.subheader("📄 تقرير النتائج")

    col1, col2, col3 = st.columns([2, 3, 2])

    with col2:

        if st.button(
            "إنشاء تقرير PDF",
            key="create_pdf_button",
            use_container_width=True
        ):
            safe_name = "".join(
                c for c in str(st.session_state.student_name)
                if c.isalnum() or c in (" ", "_", "-")
            ).strip() or "student"

            pdf_path = os.path.join(
                tempfile.gettempdir(),
                f"تقرير_{safe_name}.pdf"
            )

            pdf_file = create_pdf(
                pdf_path,
                st.session_state.student_name,
                {
                    data["name"]: round(data["percentage"] / 5)
                    for data in results.values()
                },
                job_results,
                st.session_state.selected_major,
                st.session_state.question_count
            )

            with open(pdf_file, "rb") as f:
                pdf_bytes = f.read()

            st.session_state["generated_pdf_bytes"] = pdf_bytes
            st.session_state["generated_pdf_name"] = f"تقرير_{safe_name}.pdf"
            st.success("✅ تم إنشاء التقرير بنجاح.")

        if "generated_pdf_bytes" in st.session_state:
            st.download_button(
                label="⬇️ تحميل تقرير PDF",
                data=st.session_state["generated_pdf_bytes"],
                file_name=st.session_state.get("generated_pdf_name", "report.pdf"),
                mime="application/pdf",
                use_container_width=True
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
            st.session_state.pop("generated_pdf_bytes", None)
            st.session_state.pop("generated_pdf_name", None)

            st.rerun()