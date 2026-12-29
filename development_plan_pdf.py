from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from datetime import datetime
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.units import cm
from pdf_generator import (
    FONT_NAME,
    ar,
    draw_header,
    draw_box,
    draw_section_title
)
from reportlab.platypus import Table, TableStyle
from development_plan_loader import load_development_plans
from skill_loader import load_skill_names
from career_plan_loader import load_career_plans

def draw_paragraph(
    pdf,
    text,
    x_right,
    y,
    max_width,
    font_name,
    font_size,
    line_spacing=22
):

    words = text.split()

    lines = []

    current = ""

    for word in words:

        test = current + " " + word if current else word

        if pdf.stringWidth(
            ar(test),
            font_name,
            font_size
        ) <= max_width:

            current = test

        else:

            lines.append(current)

            current = word

    if current:
        lines.append(current)

    pdf.setFont(
        font_name,
        font_size
    )

    yy = y

    for line in lines:

        w = pdf.stringWidth(
            ar(line),
            font_name,
            font_size
        )

        pdf.drawString(
            x_right - w,
            yy,
            ar(line)
        )

        yy -= line_spacing

    return yy


def draw_cell(pdf, text, x, y, w, h, center=False):

    # إطار الخلية
    pdf.rect(x, y - h, w, h)

    if center:
        pdf.setFont(FONT_NAME, 10)

        text_width = pdf.stringWidth(
            ar(text),
            FONT_NAME,
            10
        )

        pdf.drawString(
            x + (w - text_width) / 2,
            y - h / 2 + 4,
            ar(text)
        )

    else:

        draw_paragraph(
            pdf=pdf,
            text=text,
            x_right=x + w - 5,
            y=y - 15,
            max_width=w - 10,
            font_name=FONT_NAME,
            font_size=10,
            line_spacing=14
        )

def calculate_row_height(texts, widths, font_size=10, line_spacing=14):

    max_lines = 1

    for text, width in zip(texts, widths):

        words = text.split()

        current = ""

        lines = 1

        for word in words:

            test = current + " " + word if current else word

            if pdfmetrics.stringWidth(
                ar(test),
                FONT_NAME,
                font_size
            ) <= width - 10:

                current = test

            else:

                lines += 1
                current = word

        max_lines = max(max_lines, lines)

    return max(2.2 * cm, max_lines * line_spacing + 12)



def create_development_plan_pdf(
    filename,
    student_name,
    major,
    results
):

    pdf = canvas.Canvas(
        filename,
        pagesize=landscape(A4)
    )

    width, height = landscape(A4)

    draw_header(
        pdf,
        width,
        height
    )


    y = height - 50

 # ===========================
# عنوان الصفحة
# ===========================

    pdf.setFont(
        FONT_NAME,
        22
    )

    pdf.drawCentredString(
        width / 2,
        height - 95,
        ar("الخطة الشخصية لتطوير المهارات")
    )

    pdf.setFont(
        FONT_NAME,
        11
    )

    pdf.drawCentredString(
        width / 2,
        height - 120,
        ar("تم إعداد هذه الخطة تلقائياً بناءً على نتائج تقييم المهارات")
    )

    pdf.drawCentredString(
        width / 2,
        height - 138,
        ar("وتهدف إلى مساعدتك في تطوير مهاراتك والاستعداد لدخول سوق العمل.")
    )

    y = height - 170   


# ===========================
# جدول بيانات الطالب
# ===========================

    student_data = [

        [ar(student_name), ar("اسم الطالب")],

        [ar(major), ar("التخصص")],

        [ar(datetime.now().strftime("%Y-%m-%d")), ar("تاريخ إصدار الخطة")],

    ]

    table = Table(
        student_data,
        colWidths=[18*cm, 6*cm],
       
    )

    table.setStyle(

        TableStyle([

            ("GRID", (0,0), (-1,-1), 1, colors.black),

            ("BACKGROUND", (1,0), (1,-1), colors.HexColor("#E8F4FD")),

            ("FONTNAME", (0,0), (-1,-1), FONT_NAME),

            ("FONTSIZE", (0,0), (-1,-1), 12),

            ("ALIGN", (0,0), (-1,-1), "CENTER"),

            ("VALIGN", (0,0), (-1,-1), "MIDDLE"),

            ("BOTTOMPADDING", (0,0), (-1,-1), 8),

        ])

    )

    table.wrapOn(pdf, width, height)

    table.drawOn(
        pdf,
        55,
        y-75
    )

    y -= 100


    # ===========================
    # مقدمة
    # ===========================

    pdf.setFont(
        FONT_NAME,
        15
    )

    pdf.drawRightString(
        width - 40,
        y,
        ar("")
    )

    intro_text = (
    "بعد تحليل نتائج تقييم المهارات الخاصة بك، تم تحديد المهارات التي يوصى "
    "بالتركيز على تطويرها خلال المرحلة القادمة. وقد أُعدت هذه الخطة الشخصية "
    "لمساعدتك على تنمية تلك المهارات من خلال أهداف واضحة وأنشطة عملية تسهم في "
    "تعزيز جاهزيتك للدراسة والتدريب وسوق العمل، وتدعم تطوير الكفايات التي "
    "يبحث عنها أصحاب العمل. وفيما يلي المهارات التي سيتم التركيز على تطويرها:"
)

    y = draw_paragraph(
        pdf=pdf,
        text=intro_text,
        x_right=width - 40,
        y=y - 30,
        max_width=700,
        font_name=FONT_NAME,
        font_size=12,
        line_spacing=22
    )

    y -= 20
    #========================
    #حساب المهارات الضعيفة
    #=========================
    plans = load_development_plans(major)
    skill_names = load_skill_names(major)
    career_plans = load_career_plans(major)

    # ترتيب المهارات من الأضعف إلى الأقوى
    sorted_skills = sorted(
        results.items(),
        key=lambda x: x[1]["percentage"]
    )

    # المهارات التي تحتاج إلى تطوير (أقل من 80%)
    weak_skills = [
        (skill, data)
        for skill, data in sorted_skills
        if data["percentage"] < 80
    ][:3]

    if not weak_skills:
        weak_skills = sorted_skills[:3]

    # ===========================
    # المهارات التي تحتاج إلى تطوير
    # ===========================

    pdf.setFont(
        FONT_NAME,
        12
    )

    for skill_name, data in weak_skills:

        pdf.drawRightString(
            width - 60,
            y,
            ar(f"• {skill_names.get(skill_name, skill_name)}")
        )

        y -= 25

    y -= 15

    intro2 = (
    "تتضمن الصفحات التالية خطة تطوير تفصيلية لكل مهارة، تشمل أهميتها، "
    "وأهداف تطويرها، والأنشطة المقترحة، ومدة التنفيذ، ومؤشرات النجاح."
    )

    y = draw_paragraph(
        pdf,
        intro2,
        width - 40,
        y,
        700,
        FONT_NAME,
        11,
        20
    )

    y -= 20
    

    for skill_name, data in weak_skills:
        if skill_name not in plans:
            continue

        plan = plans[skill_name]

        # صفحة جديدة لكل مهارة
        pdf.showPage()

        width, height = landscape(A4)

        draw_header(
            pdf,
            width,
            height
        )

        y = height - 80


                # جلب جميع مستويات خطة المهارة
        career_plan_all = career_plans.get(skill_name, {})

        # نسبة الطالب في المهارة
        percentage = data["percentage"]

        # تحديد مستوى الخطة المناسب
        if percentage < 50:
            selected_level = "foundation"
            level_title = "خطة تأسيس المهارة"

        elif percentage < 80:
            selected_level = "development"
            level_title = "خطة تطوير المهارة"

        else:
            selected_level = "investment"
            level_title = "خطة استثمار المهارة"

        # اختيار الخطة المناسبة
        career_plan = career_plan_all.get(
            selected_level,
            {}
        )

        # عنوان المهارة

        pdf.setFont(
            FONT_NAME,
            20
        )

        pdf.drawCentredString(
            width / 2,
            y,
            ar(f"{level_title}: {plan['title']}")
        )

        y -= 40


        pdf.setFont(
            FONT_NAME,
            13
        )

        pdf.drawRightString(
            width - 60,
            y,
            ar(f"مستوى الطالب الحالي: {data['percentage']}%")
        )

        y -= 40


        table_x = 105
        table_y = y

        col_widths = [6*cm, 6*cm, 6*cm, 5*cm]
        row_height = 2.2*cm

        headers = [
            "المرحلة الثالثة",
            "المرحلة الثانية",
            "المرحلة الأولى",
            "عنصر الخطة"
        ]

        # رسم صف العناوين
        x = table_x
        for i, header in enumerate(headers):
            draw_cell(
                pdf,
                header,
                x,
                table_y,
                col_widths[i],
                row_height,
                center=True
            )
            x += col_widths[i]

        rows = [

            (
                "الهدف",
                career_plan.get("3_months", {}).get("goal", ""),
                career_plan.get("6_months", {}).get("goal", ""),
                career_plan.get("12_months", {}).get("goal", "")
            ),

            (
                "الإجراءات",
                career_plan.get("3_months", {}).get("actions", ""),
                career_plan.get("6_months", {}).get("actions", ""),
                career_plan.get("12_months", {}).get("actions", "")
            ),

            (
                "الداعمون",
                career_plan.get("3_months", {}).get("supporters", ""),
                career_plan.get("6_months", {}).get("supporters", ""),
                career_plan.get("12_months", {}).get("supporters", "")
            ),

            (
                "الاحتياجات",
                career_plan.get("3_months", {}).get("needs", ""),
                career_plan.get("6_months", {}).get("needs", ""),
                career_plan.get("12_months", {}).get("needs", "")
            ),

            (
                "مؤشر النجاح",
                career_plan.get("3_months", {}).get("success", ""),
                career_plan.get("6_months", {}).get("success", ""),
                career_plan.get("12_months", {}).get("success", "")
            )

        ]

        current_y = table_y - row_height

        for row in rows:

            x = table_x

            values = [
                row[3],   # المرحلة الثالثة
                row[2],   # المرحلة الثانية
                row[1],   # المرحلةالاولى
                row[0]    # عنصر الخطة
            ]

            for i, value in enumerate(values):

                draw_cell(
                    pdf,
                    value,
                    x,
                    current_y,
                    col_widths[i],
                    row_height,
                    center=(i == 3)
                )

                x += col_widths[i]

            current_y -= row_height
        

        # ===========================
        # جدول خطة التطوير
        # ===========================

        y = current_y - 20
            # إذا امتلأت الصفحة
        if y < 180:

            pdf.showPage()

            width, height = landscape(A4)

            
            pdf.setFont(
            FONT_NAME,
            11
            )
            y = height - 60

        draw_section_title(
            pdf,
            plan["title"],
            y,
            width
        )

        y -= 35

        pdf.setFont(
            FONT_NAME,
            11
        )

        lines = [

            "لماذا هذه المهارة مهمة؟",

            plan["importance"],

            "",

            "الهدف من التطوير:",

            plan["goal"],

            "",

            "الأنشطة المقترحة:"
        ]

        for activity in plan["activities"]:

            lines.append(f"• {activity}")

        lines.append("")

        lines.append("مدة التنفيذ:")
        lines.append(plan["duration"])


        lines.append("")

        lines.append("مؤشرات النجاح:")

        for item in plan["evaluation"]:

            lines.append(f"☐ {item}")

        for line in lines:

            pdf.drawRightString(
                width - 55,
                y,
                ar(line)
            )

            y -= 18

        y -= 20

     
    pdf.save()

    return filename
    