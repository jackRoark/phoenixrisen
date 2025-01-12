# Open the file in read mode
tuples_tpSlSubaccts = [ (1, 2, 3), (4, 5, 6), (7, 8, 9), ]
subAcct = 'gift'
side = 'short'
with open('ordersCreating\manual\phemex.txt', 'r') as file:
    # Loop through each line in the file
    for line in file:
        # Strip any leading/trailing whitespace characters
        line = line.strip().replace('PHEMEX:','').replace('.P,','')
        # Process the line (print it in this example)
        thisTuple = f"('{subAcct}', '{side}', '{line}')"
        thisTuple = (subAcct, side, line)
        print(thisTuple)
        tuples_tpSlSubaccts.append(thisTuple)
print(tuples_tpSlSubaccts)
