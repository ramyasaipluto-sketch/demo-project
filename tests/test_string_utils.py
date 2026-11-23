"""Tests for string_utils module (SCRUM-8)."""

import pytest

import string_utils


class TestReverseNormalStrings:
    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("hello", "olleh"),
            ("Python", "nohtyP"),
            ("a", "a"),
            ("ab", "ba"),
            ("racecar", "racecar"),
            ("abc123!?", "?!321cba"),
            ("héllo", "olléh"),
        ],
    )
    def test_reverses(self, text: str, expected: str) -> None:
        assert string_utils.reverse_string(text) == expected

    def test_double_reverse_is_identity(self) -> None:
        text = "The quick brown fox"
        assert string_utils.reverse_string(string_utils.reverse_string(text)) == text

    def test_returns_str_and_leaves_input_unchanged(self) -> None:
        text = "hello"
        result = string_utils.reverse_string(text)
        assert isinstance(result, str)
        assert text == "hello"


class TestReverseEmptyString:
    def test_empty_returns_empty(self) -> None:
        assert string_utils.reverse_string("") == ""


class TestReverseStringsWithSpaces:
    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("hello world", "dlrow olleh"),
            ("  leading", "gnidael  "),
            ("trailing  ", "  gniliart"),
            ("a  b   c", "c   b  a"),
            (" ", " "),
            ("   ", "   "),
        ],
    )
    def test_preserves_spaces(self, text: str, expected: str) -> None:
        assert string_utils.reverse_string(text) == expected


class TestReverseInvalidInput:
    @pytest.mark.parametrize("value", [None, 123, ["a", "b"], b"bytes"])
    def test_non_str_raises_type_error(self, value: object) -> None:
        with pytest.raises(TypeError):
            string_utils.reverse_string(value)  # type: ignore[arg-type]


class TestReverseWordsNormalSentences:
    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("hello world", "olleh dlrow"),
            ("The quick brown fox", "ehT kciuq nworb xof"),
            ("hi there!", "ih !ereht"),
            ("héllo wörld", "olléh dlröw"),
            ("abc 123", "cba 321"),
        ],
    )
    def test_reverses_each_word(self, text: str, expected: str) -> None:
        assert string_utils.reverse_words(text) == expected

    def test_double_reverse_is_identity(self) -> None:
        text = "The quick brown fox"
        assert string_utils.reverse_words(string_utils.reverse_words(text)) == text


class TestReverseWordsEmptyString:
    def test_empty_returns_empty(self) -> None:
        assert string_utils.reverse_words("") == ""


class TestReverseWordsSingleWord:
    @pytest.mark.parametrize(
        ("text", "expected"),
        [("hello", "olleh"), ("a", "a"), ("racecar", "racecar")],
    )
    def test_single_word(self, text: str, expected: str) -> None:
        assert string_utils.reverse_words(text) == expected


class TestReverseWordsWhitespace:
    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("  leading", "  gnidael"),
            ("trailing  ", "gniliart  "),
            ("a  bc   def", "a  cb   fed"),
            ("tab\tsep", "bat\tpes"),
            ("   ", "   "),
        ],
    )
    def test_preserves_whitespace(self, text: str, expected: str) -> None:
        assert string_utils.reverse_words(text) == expected


class TestReverseWordsInvalidInput:
    @pytest.mark.parametrize("value", [None, 123, ["a", "b"], b"bytes"])
    def test_non_str_raises_type_error(self, value: object) -> None:
        with pytest.raises(TypeError):
            string_utils.reverse_words(value)  # type: ignore[arg-type]


class TestIsPalindromeTrue:
    @pytest.mark.parametrize("text", ["racecar", "madam", "a", "abba", "12321", " "])
    def test_palindromes(self, text: str) -> None:
        assert string_utils.is_palindrome(text) is True


class TestIsPalindromeFalse:
    @pytest.mark.parametrize("text", ["hello", "ab", "Racecar", "race car", "abca"])
    def test_non_palindromes(self, text: str) -> None:
        assert string_utils.is_palindrome(text) is False


class TestIsPalindromeEmptyString:
    def test_empty_is_palindrome(self) -> None:
        assert string_utils.is_palindrome("") is True


class TestIsPalindromeInvalidInput:
    @pytest.mark.parametrize("value", [None, 121, ["a"], b"aba"])
    def test_non_str_raises_type_error(self, value: object) -> None:
        with pytest.raises(TypeError):
            string_utils.is_palindrome(value)  # type: ignore[arg-type]
