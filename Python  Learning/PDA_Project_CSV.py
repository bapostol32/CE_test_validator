import csv

table_format = "{:<16} {:<16} {:<10} {:<16} {:<10}"

def read_csv_file(file_name):
    with open ('cancer_risk05_v4_county.csv', mode='r') as file:
        csvreader = csv.reader(file)
        next(csvreader)
        for row in csvreader:
            print(table_format.format(row[0], row[1], row[2], row[3], row[4]))
        

def write_csv_file(csv_table, file_name):
    with open('cancer_risk05_v4_county.csv', mode='w', newline='') as file:
        csvwriter = csv.writer(file)
        csvwriter.writerow(["State Name", "Country Name", "County Code", "Population", "Risk"])
        for row in csv_table:
            csvwriter.writerow([row['State Name'], row['Country Name'], row['County Code'], row['Population'], row['Risk']])


print(table_format.format("State Name", "Country Name", "County Code", "Population", "Risk"))
read_csv_file('cancer_risk05_v4_county.csv')
table = [
    {'State Name': 'ExampleState', 'Country Name': 'ExampleCountry', 'County Code': '000', 'Population': '1000', 'Risk': 'Low'}
]
write_csv_file(table, 'cancer_risk05_v4_county.csv')
