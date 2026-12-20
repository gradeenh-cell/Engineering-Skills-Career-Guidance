

# ===========================
# حساب نتائج المهارات
# ===========================

def calculate_skills(questions, answers, skill_names):

    skills = {}

    for q, answer in zip(questions, answers):

        skill = q["skill"]

        if skill not in skills:
            skills[skill] = 0

        skills[skill] += answer

    results = {}

    for skill, score in skills.items():
        max_score = 0

        for q in questions:
            if q["skill"] == skill:
                max_score += 4

        percentage = round((score / max_score) * 100)


        results[skill] = {
            "name": skill_names.get(skill, skill),
            "score": score,
            "percentage": percentage
        }

    return results


# ===========================
# تحديد أعلى وأقل مهارة
# ===========================

def get_best_skill(results):

    return max(
        results,
        key=lambda x: results[x]["percentage"]
    )


def get_weak_skill(results):

    return min(
        results,
        key=lambda x: results[x]["percentage"]
    )

# ===========================
# حساب تطابق الطالب مع الوظائف
# ===========================

def calculate_job_match(results, jobs):

    matches = {}

    for job_id, job in jobs.items():

        total = 0
        weight_total = 0

        for skill, weight in job["skills"].items():

            if skill not in results:
                continue

            student_score = results[skill]["percentage"]

            total += student_score * weight
            weight_total += weight

        if weight_total == 0:
            match = 0
        else:
            match = round(total / weight_total)

        matches[job_id] = {
            "name": job["name"],
            "english": job["english"],
            "description": job["description"],
            "percentage": match
        }

    return sorted(
        matches.values(),
        key=lambda x: x["percentage"],
        reverse=True
    )    

# ===========================
# اقتراح المسارات المهنية حسب أعلى المهارات
# ===========================

def recommend_jobs(results, jobs, skill_jobs):

    # ترتيب المهارات من الأعلى إلى الأقل
    sorted_skills = sorted(
        results.items(),
        key=lambda x: x[1]["percentage"],
        reverse=True
    )

    # أخذ أعلى 3 مهارات
    top_skills = [
        skill[0]
        for skill in sorted_skills[:3]
    ]

    recommended = []

    # جلب الوظائف المرتبطة بأعلى المهارات
    for skill in top_skills:

        if skill in skill_jobs:

            for job_id in skill_jobs[skill]:

                if job_id in jobs:

                    if job_id not in recommended:

                        recommended.append(job_id)


    job_results = []

    # إنشاء نتيجة الوظائف
    for job_id in recommended:

        job = jobs[job_id]

        job_results.append({

            "name": job["name"],
            "english": job["english"],
            "description": job["description"],

        })


    return job_results[:4]