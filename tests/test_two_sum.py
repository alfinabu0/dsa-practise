from dsa_practise.two_sum import find_two_sum_indices_on
import pytest

@pytest.mark.parametrize("nums , target ,expected",[
    ([2, 7, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6 , [1, 2]),
    ([3, 3], 6,[0, 1])
])
def test_two_sum_on(nums, target, expected):
    assert find_two_sum_indices_on(nums, target) == expected                       


def test_no_result_two_sum_on():
    with pytest.raises(ValueError, match= "no two numbers sum to target"):
        find_two_sum_indices_on([1,2,3], 100)
        
    