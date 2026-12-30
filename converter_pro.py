print("=== CONVERTER PRO ===")
print("1, Ksh -> USD")
print("2, USD -> Ksh")
print("3, Kg -> Gram")
print("4, Km -> Mita")

chaguo = int(input("Chagua 1-4:"))

if chaguo == 1:
    ksh = float(input("Weka Ksh:"))
    usd = ksh / 130
    print(f"Ksh {ksh} = USD {usd:.2f}")

elif chaguo == 2:
    usd = float(input("Weka USD:"))
    ksh = usd*130
    print(f"USD {usd} = Ksh {ksh}")
elif chaguo == 3:
    kg = float(input("Weka Kg:"))
    print(f"{kg} Kg = {kg*1000} Gram")
elif chaguo == 4:
    km = float(input("Weka Km:"))
    print(f"{km} Km = {km*1000} Mita")
else:
    print("Chaguo sio sahihi")