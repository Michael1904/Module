from colorama import init, Fore, Style
init()

n = int(input(Fore.WHITE + "Кількість коефіцієнтів поліному: " + Style.RESET_ALL))

coeffs = list(map(float, input(Fore.YELLOW + f"Введіть {n} коефіцієнтів (від a_n до a_0): " + Style.RESET_ALL).split()))

while len(coeffs) != n:
    coeffs = list(map(float, input(Fore.RED + f"Потрібно {n} коефіцієнтів. Спробуйте ще раз: " + Style.RESET_ALL).split()))

print(Fore.CYAN + "\nКоефіцієнти поліному:" + Style.RESET_ALL)
print(" ".join(Fore.RED + (str(int(c)) if c == int(c) else str(c)) + Style.RESET_ALL for c in coeffs))

x = float(input(Fore.YELLOW + "\nВведіть дійсне число x: " + Style.RESET_ALL))

result = 0.0
for coef in coeffs:
    result = result * x + coef

print()
if abs(result) > 2_000_000_000:
    print(Fore.RED + f"ПЕРЕПОВНЕННЯ: значення P({x}) = {result} перевищує 2 000 000 000" + Style.RESET_ALL)
else:
    print(Fore.GREEN + f"P({x}) = {round(result, 10)}" + Style.RESET_ALL)
