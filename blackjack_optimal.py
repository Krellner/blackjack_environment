"""Optimal blackjack strategy module.

MIT License

Copyright (c) 2025 Florian Krellner

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from typing import Any


class OptimalStrategy:
    """Class to encapsulate the optimal player strategy."""

    def __init__(self, n_card_decks=1) -> None:
        """Initialize the OptimalStrategy.

        Args:
            n_card_decks (int): Number of decks (kept for API compatibility).
        """
        self.n_card_decks = n_card_decks

    def __call__(self, *args: Any, **kwds: Any) -> Any:
        return self.optimal(*args, **kwds)

    def _calculate_hand_value(self, hand: list) -> int:
        """Calculate the value of a hand in blackjack.

        Args:
            hand (list): List of cards in the hand.
        Returns:
            int: Total value of the hand.
        """
        value = 0
        aces = 0

        for card in hand:
            if card in ['J', 'Q', 'K']:
                value += 10
            elif card == 'A':
                aces += 1
                value += 11  # Initially count Ace as 11
            else:
                value += int(card)
        # Adjust for Aces if value exceeds 21
        while value > 21 and aces:
            value -= 10
            aces -= 1
        return value

    def _get_dealer_value(self, dealer_upcard: str) -> int:
        """Convert dealer upcard to numeric value."""
        if dealer_upcard in ['J', 'Q', 'K']:
            return 10
        elif dealer_upcard == 'A':
            return 11
        else:
            return int(dealer_upcard)

    def _has_soft_ace(self, hand: list) -> bool:
        """Check if hand has a soft ace (ace counted as 11)."""
        value = 0
        aces = 0
        for card in hand:
            if card in ['J', 'Q', 'K']:
                value += 10
            elif card == 'A':
                aces += 1
                value += 11
            else:
                value += int(card)
        # Hand has soft ace if there's an ace and counting it as 11 doesn't bust
        return aces > 0 and value <= 21

    def optimal(self, player_hand: list, dealer_upcard: str) -> bool:
        """Optimal basic strategy for blackjack (hit/stand only, no split/double).

        Based on mathematically derived optimal play charts.

        Args:
            player_hand (list): Player's hand.
            dealer_upcard (str): Dealer's visible card.
        Returns:
            bool: True to hit, False to stand.
        """
        player_value = self._calculate_hand_value(player_hand)
        dealer_value = self._get_dealer_value(dealer_upcard)
        soft_hand = self._has_soft_ace(player_hand)

        # Always stand on 21
        if player_value >= 21:
            return False

        # Soft hands (with ace counted as 11)
        if soft_hand:
            # Soft 19-20: always stand
            if player_value >= 19:
                return False
            # Soft 18: stand against 2-8, hit against 9-A
            if player_value == 18:
                return dealer_value >= 9
            # Soft 17 and below: always hit
            return True

        # Hard hands (no soft ace)
        # 17+: always stand
        if player_value >= 17:
            return False

        # 13-16: stand against 2-6, hit against 7+
        if player_value >= 13:
            return dealer_value >= 7

        # 12: stand against 4-6, hit otherwise
        if player_value == 12:
            return dealer_value < 4 or dealer_value >= 7

        # 11 and below: always hit
        return True
