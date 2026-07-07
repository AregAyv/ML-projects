#Problem 1

Valid_data = []
InvalidLines_number = 0
ValidLines_number = 0

with open('raw_data.txt', 'r') as data, open('errors.log', 'w') as errors:
    for line in data:
        info = line.rstrip('\n').split(',')
        try:
            name = info[0]
            age = int(info[1])
            score = int(info[2])
            Valid_data.append({name: (age, score)})
            ValidLines_number += 1
        except IndexError:
            errors.write(line)
            InvalidLines_number += 1
        except ValueError:
            errors.write(line)
            InvalidLines_number += 1


print(f"Valid data number vs Invalid data number is: {ValidLines_number} vs {InvalidLines_number}")

#==================================================================================================
#Problem 2

prices = {'apple': 1.5, 'milk': 2.5, 'bread': 2.0}
total_price = 0

with open('list.txt', 'r') as f:
    for line in f:
        item = line.split()
        
        try:
            item_price = prices[item[0]]
            total_price += item_price
        except KeyError:
            print(f"Item {item[0]} not found.")
        finally:
            print(f"Checked item: {item[0]}")

print(f"totel price is: {total_price}")

#==================================================================================================
#Problem 3

unique_ID = set()

try:
    with open('access.log', 'r') as old, open('unique_visitors.txt.', 'w') as new:
        for line in old:
            IP_adress = line.split(" -")
            unique_ID.add(IP_adress[0])
        
        for item in unique_ID:
            new.write(item + '\n')
except FileNotFoundError:
    print("File access.log does not exist")

#==================================================================================================
#Problem 4

scores = {}


with open('math.txt', 'r') as math, open('science.txt', 'r') as science:
    for line1, line2 in zip(math, science):
        if not line1.split() or not line2.split():
            continue

        try:
            info1 = line1.rstrip('\n').split(',')
            info2 = line2.rstrip('\n').split(',')

            student1, math_score = info1[0], info1[1]
            student2, science_score = info2[0], info2[1]
        except IndexError:
            print("There is a missing data")
            continue
        
        try:
            math_score = int(math_score)
            science_score = int(science_score)
        except ValueError:
            print("wrong type for score")
            continue

        if student1 == student2:
            scores[student1] = (math_score, science_score)
        else:
            scores[student1] = (math_score, 0)
            scores[student2] = (0, science_score)

print(scores)

#==================================================================================================
#Problem 5

Info = {}


with open('settings.cfg', 'r') as f:

    for line in f:
        if line[0] == "#" or not line.split():
            continue

        try:
            key, value = line.rstrip('\n').split('=')
        except ValueError:
            print("Missing '=' in line")
            continue
        
        if key == "MAX_PLAYERS":
            try:
                if int(value) > 100:
                   raise ValueError
            except ValueError:
                print("Too many players")
                continue
                    
                    

        if key == "DIFFICULTY":
            if value != "Easy" or value != "Hard":
                value = "Medium"          

        Info[key] = value

print(Info)
            


            




        
        
         