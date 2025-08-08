while True:
    name = input("Enter the name: ")
    new_name = name.replace(" ","")
    if new_name.isalpha():
        break
    else:
        print("Invalid name. Try again")

while True:
    NIC = input("Enter the NIC: ")
    if NIC.isnumeric() and len(NIC)==12:
        format_ = "New"
        year = NIC[0:4]
        break
    elif NIC.isalnum() and len(NIC)==10 and (NIC[9]== "X" or NIC[9]=="x" or NIC[9]=="V" or NIC[9]=="v"):
        format_ = "Old"
        year = "19" + NIC[0:2]
        break
    else:
        print("Invalid format. Try again")

print(f"Name: {name}")
print(f"NIC: {NIC} ({format_} Format)")
print(f"Birth Year: {year}")
