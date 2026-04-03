import random
import string
original_nick = input("введіть своє ім'я англійською мовою")

numerosso = random.randint(100,9999)
number_nickname = original_nick + str(numerosso)

stringegegeg = ["_",".","-"]
sep = random.choice(stringegegeg)
letters = ''.join(random.choices(string.ascii_lowercase, k=3))
nickname2 = original_nick + sep + letters

prefixeee = ["Pro","Ultra" ,"Super"]
prefix = random.choice(prefixeee)
name_cap = original_nick.capitalize()
digits = ''.join(random.choices(string.digits, k=2))
nickname3 = prefix + name_cap + digits

print("Варіанти нікнейму:\n")
print(f"1.{number_nickname}")
print(f"2.{nickname2}")
print(f"3.{nickname3}")