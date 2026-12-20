from urllib.parse import quote_plus
from jobs.keywords import job_keywords


# ===========================
# منصات البحث عن فرص العمل
# ===========================

JOB_PLATFORMS = {

    "LinkedIn": "linkedin.com/jobs",

    "Bayt": "bayt.com",

    "Akhtaboot": "akhtaboot.com",

    "Tanqeeb": "tanqeeb.com"

}


# ===========================
# إنشاء كلمات البحث
# ===========================
def get_job_keywords(job_name):

    if job_name in job_keywords:

        return job_keywords[job_name]

    return [job_name]




# ===========================
# إنشاء رابط LinkedIn حسب وظائف الطالب
# ===========================

def build_job_search_links(job_results):

    all_keywords = []


    for job in job_results:

        all_keywords.append(job["name"])

        all_keywords.append(job["english"])



    # إزالة التكرار

    all_keywords = list(
        dict.fromkeys(all_keywords)
    )


    if not all_keywords:
        return {}



    search_text = " OR ".join(
        f'"{word}"'
        for word in all_keywords
    )

    search_links = {}


    # LinkedIn

    search_links["LinkedIn"] = (
        "https://www.linkedin.com/jobs/search/?keywords="
        + quote_plus(search_text)
        + "&location=Jordan"
    )


    # Bayt

    search_links["Bayt"] = (
        "https://www.bayt.com/ar/jordan/jobs/?q="
        + quote_plus(search_text)
    )





    return search_links