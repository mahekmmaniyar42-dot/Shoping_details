shoes = input("Enter shoes name: ")
shoes_price = float(input("Enter shoes price: "))

clothes = input("Enter clothes name: ")
clothes_price = float(input("Enter clothes price: "))

smartphone = input("Enter smartphone name: ")
smartphone_price = float(input("Enter smartphone price: "))

smartwatch = input("Enter smartwatch name: ")
smartwatch_price = float(input("Enter smartwatch price: "))

speaker = input("Enter Bluetooth speaker name: ")
speaker_price = float(input("Enter Bluetooth speaker price: "))

total = shoes_price + clothes_price + smartphone_price + smartwatch_price + speaker_price

print("\n----- Shopping Details -----")
print("Shoes:", shoes, "Price:", shoes_price)
print("Clothes:", clothes, "Price:", clothes_price)
print("Smartphone:", smartphone, "Price:", smartphone_price)
print("Smartwatch:", smartwatch, "Price:", smartwatch_price)
print("Bluetooth Speaker:", speaker, "Price:", speaker_price)

print("Total Shopping Amount:", total)