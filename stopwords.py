import os

# Current folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Data folder path
DATA_FOLDER = os.path.join(BASE_DIR, "data")


def get_stopwords(language):
    """
    Load stopwords of a given language.

    Example:
        get_stopwords("telugu")
    """

    language = language.lower()

    filename = os.path.join(DATA_FOLDER, f"{language}.txt")

    if not os.path.isfile(filename):
        raise ValueError(
            f"Language '{language}' is not supported."
        )

    stopwords = []

    with open(filename, "r", encoding="utf-8") as file:

        for word in file:

            word = word.strip()

            if word != "":
                stopwords.append(word)

    return stopwords