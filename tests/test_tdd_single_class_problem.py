from lib.tdd_single_class_problem import *
import pytest

def test_for_beginning_capital_letter_and_end_punctuation_mark():
    grammar_checker = GrammarStats()
    assert grammar_checker.check("Hello, I am Ben!") == True
    assert grammar_checker.check("Hello, I am Ben.") == True
    assert grammar_checker.check("Hello, I am Ben?") == True

def test_check_for_incorrect_strings():
    grammar_checker = GrammarStats()
    assert grammar_checker.check("Hello, I am Ben") == False
    assert grammar_checker.check("hello, I am Ben.") == False
    assert grammar_checker.check("Hello, I am Ben%") == False

def test_check_for_empty_string():
    grammar_checker = GrammarStats()
    with pytest.raises(Exception) as e:
        grammar_checker.check("")
    assert str(e.value) == "No text inputted."

def test_percentage_good_calculates_50_for_50():
    grammar_checker = GrammarStats()
    grammar_checker.check("Hello, I am Ben!") 
    grammar_checker.check("Hello, I am Ben.") 
    grammar_checker.check("Hello, I am Ben?")
    grammar_checker.check("Hello, I am Ben") 
    grammar_checker.check("hello, I am Ben.") 
    grammar_checker.check("Hello, I am Ben%") 
    assert grammar_checker.percentage_good() == 50

