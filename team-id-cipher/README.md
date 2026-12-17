# Practice: Team ID Cipher

## Question

Write a Python program to print an encoding of the IDs of the teams whose home jersey colour differs from their away jersey colour.

The encoding is a shift cipher:

- **Letters:** if `pos` is the letter's position in the alphabet (A = 1, ..., Z = 26), replace it with the letter at position `(pos + 7) mod 26`. For example, M (13) becomes T (20).
- **Digits:** replace digit `d` with `(d + 7) mod 10`. For example, 3 becomes 0.

List the IDs in ascending order before encoding them, one per line.

## Table used

`teams(team_id, name, city, playground, jersey_home_color, jersey_away_color)`

## Approach

- Filter teams with `jersey_away_color <> jersey_home_color` and sort by `team_id` in SQL.
- Encode each ID character by character in Python, building a new string.
- Letters keep their original case.

Solution: [solution.py](solution.py)
