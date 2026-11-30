employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'

# Position
job_title = 'Software Engineer'

# write selected employees to a file
with open(position_file, "w") as out_file:
    with open(employees_file,"r") as in_file:
        content=in_file.read()
        for line in content:
            if job_title in line:
                out_file.write(line)