import importlib


def load_development_plans(major):

    if major == "الهندسة الميكانيكية":
        module = importlib.import_module(
            "development_plans.mechanical"
        )

    elif major == "الهندسة الكهربائية":
        module = importlib.import_module(
            "development_plans.electrical"
        )

    else:
        module = importlib.import_module(
            "development_plans.automotive"
        )

    return module.development_plans