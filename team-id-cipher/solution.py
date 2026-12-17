import os
import sys
import psycopg2

conn = psycopg2.connect(database=sys.argv[1], user=os.environ.get('PGUSER'),
                        password=os.environ.get('PGPASSWORD'),
                        host=os.environ.get('PGHOST'), port=os.environ.get('PGPORT'))

cur = conn.cursor()
query = """select t.team_id
           from teams as t
           where t.jersey_away_color <> t.jersey_home_color
           order by t.team_id asc"""

cur.execute(query)
result = cur.fetchall()

alpha = 'abcdefghijklmnopqrstuvwxyz'

for x in result:
    new = ''
    for i in x[0]:
        if i.isdigit():
            new += str((int(i) + 7) % 10)
        elif i.isalpha():
            c = alpha[(alpha.index(i.lower()) + 7) % 26]
            new += c.upper() if i.isupper() else c
        else:
            new += i
    print(new)

cur.close()
conn.close()
