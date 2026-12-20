from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
import arabic_reshaper
from bidi.algorithm import get_display
from datetime import datetime
import os

# ===========================
# تسجيل الخط
# ===========================

FONT_NAME = "Noto"

pdfmetrics.registerFont(
    TTFont(
        FONT_NAME,
        "NotoNaskhArabic-Regular.ttf"
    )
)


# ===========================
# معالجة العربية
# ===========================

def ar(text):
    reshaped = arabic_reshaper.reshape(str(text))
    return get_display(reshaped)


# ===========================
# عنوان القسم
# ===========================

def draw_section_title(pdf, text, y, width):

    pdf.setFillColor(
        colors.HexColor("#0F4C81")
    )

    pdf.roundRect(
        35,
        y - 8,
        width - 70,
        28,
        6,
        fill=1,
        stroke=0
    )

    pdf.setFillColor(colors.white)

    pdf.setFont(
        FONT_NAME,
        14
    )

    pdf.drawCentredString(
        width / 2,
        y,
        ar(text)
    )

    pdf.setFillColor(colors.black)


# ===========================
# صندوق
# ===========================

def draw_box(pdf, x, y, w, h):

    pdf.setStrokeColor(
        colors.HexColor("#C8CDD2")
    )

    pdf.roundRect(
        x,
        y,
        w,
        h,
        8,
        stroke=1,
        fill=0
    )

# ===========================
# رأس التقرير
# ===========================

def draw_header(pdf, width, height):

    # شعار BTEC
    pdf.drawImage(
        "assets/btec_logo.png",
        45,
        height - 72,
        width=120,
        height=55,
        preserveAspectRatio=True,
        mask="auto"
    )

    # شعار المشروع
    pdf.drawImage(
        "assets/project_logo.png",
        width - 135,
        height - 72,
        width=120,
        height=55,
        preserveAspectRatio=True,
        mask="auto"
    )

# ===========================
# شريط المهارة
# ===========================

def draw_skill_bar(pdf, x, y, label, score):

    pdf.setFont(
        FONT_NAME,
        11
    )

    # اسم المهارة

    pdf.drawRightString(
        550,
        y-17,
        ar(label)
    )


    # خلفية الشريط

    pdf.setFillColor(
        colors.HexColor("#E6E6E6")
    )

    pdf.roundRect(
        x,
        y - 18,
        160,
        12,
        4,
        fill=1,
        stroke=0
    )


    # لون المستوى

    if score >= 17:
        color = "#2E7D32"

    elif score >= 14:
        color = "#F9A825"

    else:
        color = "#C62828"


    pdf.setFillColor(
        colors.HexColor(color)
    )

    pdf.roundRect(
        x,
        y - 18,
        (score / 20) * 160,
        12,
        4,
        fill=1,
        stroke=0
    )


    pdf.setFillColor(colors.black)

    pdf.setFont(
        FONT_NAME,
        10
    )

    percentage = round((score / 20) * 100)
    pdf.drawString(
    x + 170,
    y - 15,
    f"{percentage}%"
)
        

# ===========================
# إنشاء التقرير
# ===========================

def create_pdf(
    filename,
    student_name,
    results,
    job_results,
    major,
    assessment_type 
):

    pdf = canvas.Canvas(
        filename,
        pagesize=A4
    )

    width, height = A4

    draw_header(
    pdf,
    width,
    height
    )

    margin = 45

    y = height - 50


    # ===========================
    # العنوان
    # ===========================

    draw_section_title(
        pdf,
        "Engineering Skills & Career Guidance",
        y-60,
        width
    )

    y -= 105


    pdf.setFont(
        FONT_NAME,
        18
    )

    pdf.drawCentredString(
        width / 2,
        y,
        ar("تقرير تحليل المهارات والإرشاد المهني")
    )


    y -= 45


    # ===========================
    # معلومات الطالب
    # ===========================

    draw_box(
        pdf,
        35,
        y - 50,
        width - 70,
        65
    )


    pdf.setFont(
        FONT_NAME,
        12
    )

    # السطر الأول

    pdf.drawRightString(
        width - 55,
        y - 3,
        ar(
            f"اسم الطالب : {student_name}"
        )
    )

    pdf.drawString(
        85,
         y - 3,
        ar(
            f"تاريخ التقرير : {datetime.now().strftime('%Y-%m-%d')}"
        )
    )

   # السطر الثاني

    pdf.drawRightString(
        width - 55,
        y - 27,
        ar(
            f"التخصص : {major}"
        )
    )

    pdf.drawString(
        55,
        y - 27,
        ar(
            f"نوع التقييم : {assessment_type}"
        )
    )
    y -= 85
    # ===========================
    # نتائج المهارات
    # ===========================

    draw_section_title(
        pdf,
        "نتائج المهارات",
        y,
        width
    )


    y -= 35


    sorted_skills = sorted(
        results.items(),
        key=lambda x: x[1],
        reverse=True
    )


    for skill, score in sorted_skills:

        draw_skill_bar(
            pdf,
            90,
            y,
            skill,
            score
        )

        y -= 35


    y -= 30


    # ===========================
    # المسارات المهنية
    # ===========================

    draw_section_title(
        pdf,
        "المسارات المهنية المقترحة",
        y,
        width
    )


    y -= 35


    pdf.setFont(
        FONT_NAME,
        12
    )


    for index, job in enumerate(job_results):

        pdf.drawRightString(
            width - margin,
            y,
            ar(
                f"{index + 1}. {job['name']}"
            )
        )

        y -= 25



    y -= 15

    # إذا لم يتبق مكان كافٍ للتوصية، انتقل لصفحة جديدة
    if y < 220:

        pdf.showPage()

        y = height - 50
    # ===========================
    # التوصية
    # ===========================

    draw_section_title(
        pdf,
        "التوصية المهنية",
        y,
        width
    )


    y -= 35


    pdf.setFont(
        FONT_NAME,
        11
    )

    # أعلى 3 مهارات

    top_skills = [
        skill
        for skill, score in sorted_skills[:3]
    ]


    # أضعف مهارة

    # المهارات التي تحتاج إلى تطوير

    development_skills = [
        skill
        for skill, score in sorted_skills
        if score < 14
    ]

    # تحديد المهارات التي تحتاج إلى تطوير
    development_skills = [
        skill
        for skill, score in sorted_skills
        if score < 16
    ]


    recommendation_lines = [
        "أظهرت نتائج التقييم امتلاكك مستوى جيدًا في مجموعة من المهارات الأساسية، ومن أبرز نقاط القوة لديك:",
        f"• {top_skills[0]}",
        f"• {top_skills[1]}",
        f"• {top_skills[2]}",
        ""
    ]


    if development_skills:

        recommendation_lines.append(
            "المهارات التي يوصى بالتركيز على تطويرها:"
        )

        for skill in development_skills:
            recommendation_lines.append(
                f"• {skill}"
            )

    else:

        recommendation_lines.append(
            "جميع المهارات لديك ضمن المستوى الجيد، مع أهمية الاستمرار في التطوير."
        )


    recommendation_lines.extend([
        "",
        "ننصح بالمشاركة في المشاريع التطبيقية والتدريب العملي لتعزيز الجاهزية لسوق العمل.",
        
    ])


    

    for line in recommendation_lines:

        pdf.drawRightString(
            width - margin,
            y,
            ar(line)
        )

        y -= 20



    y -= 15


    # ===========================
    # الملاحظة
    # ===========================

    draw_box(
        pdf,
        35,
        y - 45,
        width - 70,
        45
    )


    pdf.setFont(
        FONT_NAME,
        10
    )


    note = (
        "هذا التقرير مخصص للإرشاد المهني فقط، "
        "ويهدف إلى مساعدة الطالب في معرفة نقاط القوة "
        "والمهارات التي تحتاج إلى تطوير."
    )


    pdf.drawRightString(
        width - 55,
        y - 20,
        ar(note)
    )


    # ===========================
    # تذييل
    # ===========================

    pdf.setFont(
        FONT_NAME,
        9
    )


    pdf.drawCentredString(
        width / 2,
        30,
        ar(
            "Engineering Skills & Career Guidance | Version 1.0"
        )
    )


    pdf.save()


    return filename