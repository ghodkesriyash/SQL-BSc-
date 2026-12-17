# Practice: Jersey Number Lookup

## Question

Write a Python program to print the jersey number of a player. The player's name is given in a file named `player.txt`, in the same folder as the program.

The output is only the jersey number, with no spaces. For example, if the number is 99, the output is:

```
99
```

## Table used

`players(player_id, name, dob, jersey_no, team_id)`

## Approach

- Read the name from `player.txt` and remove the trailing newline with `strip()`.
- Query `players` for that name, passing it as a `%s` parameter. This is safer than joining it into the SQL string.
- Print the jersey number.

Solution: [solution.py](solution.py)
