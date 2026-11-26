numbers = []

for i in range(5):
    number = int(input(f"Digite o {i + 1} número:"))
    numbers.append(number)

greater = max(numbers)
least = min(numbers)
add = sum(numbers)
average =  add / len(numbers)

order = sorted(numbers)

print("\n--- RESULTADOS ---")
print("Lista completa:", numbers)
print("Maior número:", greater)
print("Menor número:", least)
print("Soma:", add)
print("Média:", average)
print("Ordem crescente:", order)

