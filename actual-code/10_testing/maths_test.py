from maths import add
import pytest

def test_returns_the_correct_answer_when_given_two_whole_numbers():
  # Arrange   -   Given
  number1  = 10
  number2  = 20
  expected = 30
  
  # Act      -    When
  result = add(number1, number2)

  # Assert  -  Then
  assert result == expected

# Edge cases -> big numbers, decimals, tiny numbers, negatives
def test_returns_the_correct_answer_when_given_two_large_whole_numbers():
  assert 2_000_000 == add(1_000_000, 1_000_000)


@pytest.mark.parametrize("number1, number2, expected", (
 (-100, -100, -200),
 (1, 3_000_000, 3_000_001),
 (-7, 5, -2) 
))
def test_returns_the_correct_answer_when_given_pairs_of_numbers(number1, number2, expected):
  assert expected == add(number1, number2)

@pytest.mark.parametrize("number1, number2, expected", (
 (-1.1, -1.1, -2.2),
 (0.1, 3_000_000, 3_000_000.1),
 (-7.5, 5.5, -2) 
))
def test_returns_the_correct_answer_when_given_two_decimals(number1, number2, expected):
  assert 0.3 == round(add(0.1, 0.2), 10)

@pytest.mark.parametrize("number1, number2", (
 ("1", "1"),
 ([], []),
 ({}, {}),
 ((), ()),
 (True, True) 
))
def test_raises_typeerror_when_given_non_numbers(number1, number2):
  with pytest.raises(TypeError):
    add(number1, number2)