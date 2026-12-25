import csv
import io

row = next(csv.DictReader(io.StringIO("sign,lucky_number\n양자리,3\n")))
print(type(row["lucky_number"]))
