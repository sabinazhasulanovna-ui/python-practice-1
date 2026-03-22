#Task 1 — Variant D
#a) Input & Variables
name=input("Enter customer name: ")
item1=input("Enter name of item 1: ")
item1_price=float(input("Enter price of item 1(KZT): "))
item2_name=input("Enter name of item 2: ")
item2_price=float(input("Enter price of item 2 (KZT): "))
people_number=int(input("Enter number of people "))
#b) Calculations
subtotal=item1_price + item2_price
print("Subtotal:", subtotal)
tip=subtotal*0.10
print("Tip:", tip)
total=subtotal+tip
print("Total:", total)
per_person=total/people_number
print("Per person:", per_person)
#c) Formatted Output
print("=" * 30)
print("          CAFE BILL")
print("=" * 30)
print("Customer :", name)
print(item1, ":", item1_price, "KZT")
print(item2_name, ":", item2_price, "KZT")
print("-" * 30)
print("Subtotal :", subtotal, "KZT")
print("Tip (10%) :", tip, "KZT")
print("Total :", total, "KZT")
print("Per person :", per_person, "KZT")
print("=" * 30)
#d)Comparison
print("Tip included:", tip > 0)
print("Bill over 5000 KZT:", total > 5000)

                    
