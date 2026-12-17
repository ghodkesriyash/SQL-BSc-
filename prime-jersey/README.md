# Practice 1: Prime Jersey

## Question

Write a Python program to print the names of the players and the team of each player, for all players whose jersey number is a prime number.

1. Order the list in reverse alphabetical order of player names. If two or more players have the same name, sort further on team name, again in reverse alphabetical order.
2. Output format: player name, a comma, a space, then the team name.

### Example

Arjun (jersey 5) plays for All Stars and Pranav (jersey 7) plays for Amigos:

```
Pranav, Amigos
Arjun, All Stars
```

## Tables used (FLIS schema)

- `players(player_id, name, dob, jersey_no, team_id)`
- `teams(team_id, name, city, playground, jersey_home_color, jersey_away_color)`

`players.team_id` references `teams.team_id`.

## Approach

- Join `players` with `teams` to get the team name.
- Sort in SQL with `ORDER BY p.name DESC, t.name DESC`.
- Check for primes in Python.

Solution: [solution.py](solution.py)
