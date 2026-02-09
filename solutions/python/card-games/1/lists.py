"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    """Create a list containing the current and next two round numbers.

    :param number: int - current round number.
    :return: list - current round and the two that follow.
    """

    num_with_next_two = list()
    num_with_next_two.append(number)
    num_with_next_two.append(number+1)
    num_with_next_two.append(number+2)

    return num_with_next_two

def concatenate_rounds(rounds_1, rounds_2):
    """Concatenate two lists of round numbers.

    :param rounds_1: list - first rounds played.
    :param rounds_2: list - second set of rounds played.
    :return: list - all rounds played.
    """
    new_list = list()
    new_list = rounds_1 + rounds_2
    return new_list

def list_contains_round(rounds, number):
    """Check if the list of rounds contains the specified number.

    :param rounds: list - rounds played.
    :param number: int - round number.
    :return: bool - was the round played?
    """

    for item in rounds:
        if item == number:
            return True
    return False


def card_average(hand):
    """Calculate and returns the average card value from the list.

    :param hand: list - cards in hand.
    :return: float - average value of the cards in the hand.
    """

    return sum(hand)/len(hand)


def approx_average_is_average(hand):
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    :param hand: list - cards in hand.
    :return: bool - does one of the approximate averages equal the `true average`?
    """

    if sum(hand)/len(hand) == (hand[0] + hand[len(hand) - 1])/2 or sum(hand)/len(hand) - hand[int(len(hand)//2)] == 0:
        return True
    else:
        return False


def average_even_is_average_odd(hand):
    """Return if the (average of even indexed card values) == (average of odd indexed card values).

    :param hand: list - cards in hand.
    :return: bool - are even and odd averages equal?
    """

    hand_even = list()
    hand_odd = list()
    for i in range(len(hand)):
        if i % 2 ==0:
            hand_even.append(hand[i])
        if i % 2 != 0:
            hand_odd.append(hand[i])
    
    return sum(hand_even)/len(hand_even) == sum(hand_odd)/len(hand_odd)


def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2.

    :param hand: list - cards in hand.
    :return: list - hand with Jacks (if present) value doubled.
    """
    if hand[len(hand)-1] == 11:
        hand[len(hand)-1] = 2* hand[len(hand)-1]
    return hand
