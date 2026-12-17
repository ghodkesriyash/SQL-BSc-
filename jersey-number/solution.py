import os
import sys
import psycopg2

file = open("player.txt", "r")
name = file.read().strip()
file.close()

conn = psycopg2.connect(database=sys.argv[1], user=os.environ.get('PGUSER'),
                        password=os.environ.get('PGPASSWORD'),
                        host=os.environ.get('PGHOST'), port=os.environ.get('PGPORT'))

cur = conn.cursor()
query = "select jersey_no from players where name = %s"
cur.execute(query, (name,))
result = cur.fetchall()
for i in result:
    print(i[0])

cur.close()
conn.close()
