
R = {'R':6, 'O':1, 'Y':2, 'G':3, 'B':4, 'V':5}
O = {'R':5, 'O':6, 'Y':1, 'G':2, 'B':3, 'V':4}
Y = {'R':4, 'O':5, 'Y':6, 'G':1, 'B':2, 'V':3}
G = {'R':3, 'O':4, 'Y':5, 'G':6, 'B':1, 'V':2}
B = {'R':2, 'O':3, 'Y':4, 'G':5, 'B':6, 'V':1}
V = {'R':1, 'O':2, 'Y':3, 'G':4, 'B':5, 'V':6}


tables = {"R":R, "O":O, "Y":Y, "G":G, "B":B, "V":V}

#test ="VVVVVV"

#for i in test:
#    print(R[i])

def check_val(waypoints):
    waypoints = waypoints.upper()
    distances = []
    for idx, ch in enumerate(waypoints):
        if idx == 0:
            distances.append(R[ch])
        else:
            prev = waypoints[idx - 1]
            distances.append(tables[prev][ch])
    total_distance = sum(distances)
    print(total_distance)
    return total_distance

with open("input2.txt") as f:
    check_val(f.read().strip())
