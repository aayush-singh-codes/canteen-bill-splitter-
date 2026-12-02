# Canteen Bill & Expense Splitter

canteen_name = input("Canteen ka naam likho: ")
total_bill = float(input("Total bill kitna hua: "))
extra_charge = float(input("Extra charge ya tip kitna hai: "))
total_friends = int(input("Kitne dost hai: "))

grand_total = total_bill + extra_charge
per_person = grand_total / total_friends
canteen_name = canteen_name.title()

print("------------------------------")
print("Canteen:", canteen_name)
print("Grand Total Rs.:", grand_total)
print("Har dost ka hissa Rs.:", per_person)
print("------------------------------")
