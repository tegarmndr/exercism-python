"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""

FACE_CARDS = {'J', 'Q', 'K'}

def value_of_card(card: str):
    """Determine the scoring value of a card.

    Parameters:
        card (str): The given card.

    Returns:
        int: The value of a given card.  See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.
    """

    if card in FACE_CARDS:
        return 10
    elif card == 'A':
        return 1
    else:
        return int(card)
        


def higher_card(card_one: str, card_two: str):
    """Determine which card has a higher value in the hand.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.

    Returns:
        str or tuple: The resulting tuple contains both cards if they are of equal value.
    """

    if value_of_card(card_one) == value_of_card(card_two):
        return (card_one, card_two)
    elif value_of_card(card_one) > value_of_card(card_two):
        return card_one
    else:
        return card_two


def value_of_ace(card_one: str, card_two: str):
    """Calculate the most advantageous value for an upcoming ace card.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 11 (if already in hand)
        3.  '2' - '10' = numerical value.

    Returns:
        int: Either 1 or 11, which is the value of the upcoming ace card.
    """

    if card_one == 'A' or card_two == 'A':
        return 1
    elif value_of_card(card_one) + value_of_card(card_two) <= 10:
        return 11
    else:
        return 1


def is_blackjack(card_one: str, card_two: str):
    """Determine if the hand is a 'natural' or 'blackjack'.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 11 (if already in hand)
        3.  '2' - '10' = numerical value.

    Returns:
        bool: Is the hand is a blackjack (two cards worth 21).
    """

    if value_of_ace(card_one, card_two) == 11:
        return False

    if card_one != 'A' and card_two != 'A':
        return False

    if card_one == 'A' and card_two == 'A':
        return False
        
    return True


def can_split_pairs(card_one: str, card_two: str):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """

    if card_one == 'A' and card_two == 'A':
        return True

    if card_one == 'A' or card_two == 'A':
        return False
        
    if value_of_card(card_one) != value_of_card(card_two):
        return False

    return True


def can_double_down(card_one: str, card_two: str):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """

    if value_of_card(card_one) + value_of_card(card_two) not in (9, 10, 11):
        return False

    return True
