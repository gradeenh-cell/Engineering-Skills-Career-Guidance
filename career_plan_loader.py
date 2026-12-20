import importlib


def load_career_plans(major):

    if major == "الهندسة الميكانيكية":

        module = importlib.import_module(
            "career_development_plans.mechanical_plan"
        )

    elif major == "الهندسة الكهربائية":

        module = importlib.import_module(
            "career_development_plans.electrical_plan"
        )

    else:

        module = importlib.import_module(
            "career_development_plans.automotive_plan"
        )


    return module.development_tables