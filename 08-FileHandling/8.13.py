# Calculates the total value of money spent
#
import re # module for regular expressions

# file name with shopping report
email_file = 'report.txt'

# read the content of email
with open(email_file,"r", encoding="utf-8") as file:
    text=file.read()


# regular expression pattern
# for amounts
pattern = '(\d+)\s*€'

# extract numbers from email
# tip: findall() method returns an array
amounts = re.findall(pattern, text)

# calculate the total purchases
total=0
for amount in amounts:
    total=total+amount

# print result
print(total)