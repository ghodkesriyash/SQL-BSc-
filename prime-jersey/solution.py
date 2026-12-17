import sys
import os
import psycopg2


def isprime(n):
    if n < 2:
        return False
    x = 2
    while x * x <= n:
        if n % x == 0:
            return False
        x += 1
    return True


conn = psycopg2.connect(database=sys.argv[1], user=os.environ.get('PGUSER'),
                        password=os.environ.get('PGPASSWORD'),
                        host=os.environ.get('PGHOST'), port=os.environ.get('PGPORT'))

cur = conn.cursor()
query = """select p.name, t.name, p.jersey_no
           from players p
           join teams t on p.team_id = t.team_id
           order by p.name desc, t.name desc"""
cur.execute(query)
result = cur.fetchall()
for i in result:
    if isprime(i[2]):
        print(i[0] + ', ' + i[1])

cur.close()
conn.close()
