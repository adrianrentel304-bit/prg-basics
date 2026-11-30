file_name = 'it_company.csv'
with open(file_name, "r") as file:
    content=file.read()
job_title = 'Software Engineer'

for line in content:
    if job_title in line:
        print(line)