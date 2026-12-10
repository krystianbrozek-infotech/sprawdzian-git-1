# Sprawdzian Git - zadanie 1
# Nie zgaduj wyniku z kodu. Uruchom plik w VS Code (przycisk Run
# albo w terminalu: python kod.py) i przepisz kod do formularza.
 
def s(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, (a + b) % 97
    return a
 
z = [71, 105, 116, 72, 117, 98]
w = ""
for i, c in enumerate(z):
    k = (c ^ s(i + 7)) * (i + 3) % 26
    w += chr(65 + k)
 
n = sum(s(x % 50) * (j + 1) for j, x in enumerate(z)) % 9000 + 1000
print("Kod potwierdzenia:", w + "-" + str(n))
 
