try:
    fhand = open('data/interactions.txt')
except: 
    print("File cannot be opened.")
    exit()

dangerous = set()
# note: I am using tuples here in both directions (front/reverse) for faster filtration than a dictionary

for line in fhand:
    line = line.rstrip().lower()
    drugs = line.split(',')
    dangerous.add((drugs[0].strip(), drugs[1].strip()))
    dangerous.add((drugs[1].strip(), drugs[0].strip()))

try:
    fopen = open('data/patients.txt')
except:
    print("File cannot be opened.")
    exit()

patientinfo = {}

for line in fopen:
    line = line.rstrip().lower()
    idandmeds = line.split('|')
    patientid = idandmeds[0]
    meds = idandmeds[1]
    indivmeds = meds.split(',')
    indivmeds = [m.strip() for m in indivmeds]
    patientinfo[patientid] = indivmeds

count = 0
patients_with_interactions = set()

for patientid, meds in patientinfo.items():
    for i in range(len(meds)):
        for j in range(i+1, len(meds)):
            drug1 = meds[i]
            drug2 = meds[j]

            

            if (drug1, drug2) in dangerous:
                print(f"Patient {patientid}: {drug1} + {drug2}")
                count += 1
                patients_with_interactions.add(patientid)
            
            
            

print(f"Total interactions found:", {count})
print(f"Total patients with interactions:", {len(patients_with_interactions)})


        






