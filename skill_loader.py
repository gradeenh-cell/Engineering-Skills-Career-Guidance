import importlib


def load_skill_names(major):

    if major == "الهندسة الميكانيكية":

        module = importlib.import_module(
            "questions.mechanical"
        )

    elif major == "الهندسة الكهربائية":

        module = importlib.import_module(
            "questions.electrical"
        )

    else:

        module = importlib.import_module(
            "questions.automotive"
        )

    return module.skill_names