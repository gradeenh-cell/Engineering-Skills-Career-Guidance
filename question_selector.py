import random


def select_questions(all_questions, number):

    # إذا اختار 100 سؤال نرجع كل الأسئلة
    if number == 100:
        return all_questions


    # عدد الأسئلة من كل مهارة
    questions_per_skill = number // 10


    # تجميع الأسئلة حسب المهارة
    skills = {}

    for q in all_questions:

        skill = q["skill"]

        if skill not in skills:
            skills[skill] = []

        skills[skill].append(q)


    selected_questions = []


    # اختيار العدد المطلوب من كل مهارة
    for skill_questions in skills.values():

        selected_questions.extend(
            random.sample(
                skill_questions,
                questions_per_skill
            )
        )


    # خلط ترتيب الأسئلة
    random.shuffle(selected_questions)


    return selected_questions