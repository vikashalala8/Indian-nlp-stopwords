from .stopwords import get_stopwords


def remove_stopwords(text, language):
    """
    Remove stopwords from a sentence.
    """

    stop_words = set(get_stopwords(language))

    words = text.split()

    filtered = []

    for word in words:

        if word not in stop_words:
            filtered.append(word)

    return filtered


def count_stopwords(text, language):
    """
    Count stopwords in a sentence.
    """

    stop_words = set(get_stopwords(language))

    count = 0

    for word in text.split():

        if word in stop_words:
            count += 1

    return count


def highlight_stopwords(text, language):
    """
    Highlight stopwords by surrounding them with [].
    """

    stop_words = set(get_stopwords(language))

    result = []

    for word in text.split():

        if word in stop_words:

            result.append(f"[{word}]")

        else:

            result.append(word)

    return " ".join(result)