from scoring.words import frequencies, score_word, total_score


def test_plain_letters_score_one_each():
    assert score_word("are") == 3


def test_z_scores_ten():
    assert score_word("zoo") == 12


def test_k_scores_five():
    assert score_word("kit") == 7


def test_j_scores_five():
    assert score_word("jet") == 7


def test_upper_case_scores_like_lower_case():
    assert score_word("Zoo") == score_word("zoo") == 12


def test_book_example_total():
    # The book's own example: ["these", "are", "my", "words"]
    assert total_score(["these", "are", "my", "words"]) == 25


def test_total_of_nothing_is_zero():
    assert total_score([]) == 0


def test_frequencies_counts_letters():
    assert frequencies("mississippi") == {"m": 1, "i": 4, "s": 4, "p": 2}
