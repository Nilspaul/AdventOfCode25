
file = open("first/input.txt")
lines = list(map(lambda x: x.strip(), file.readlines()))
file.close()

# Tresor = Array 0 - 99
# L oder R geben an ob nach links oder rechts herum geht
# Anzahl gibt an wie viele Schritte gegangen werden müssen

# Ist ein Kreis -> bei 5 - 10 nach links = 95
# Start ist 50

# count anzahl wo man bei 0 landet


ciffer = list(range(100)) 
start = 50 
countTimes = 0 
current = start 

for line in lines: 
    dir = line.startswith("L") and "L" or "R" 
    anzahl = int(line[1:]) 
    
    for i in range(anzahl): 
        if dir == "L": 
            current = current - 1 
        
            if current < 0: 
                current = 100 - abs(current) 
        else: 
            current = current + 1 
            if current >= 100: 
                current = abs(current - 100) 
        
        if current == 0: 
            countTimes += 1 
            
        print(current) 
        print(countTimes)
# 5941 ist das Passwort