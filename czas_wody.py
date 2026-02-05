import math

# --- FUNKCJA OBLICZAJĄCA CZAS CHŁODZENIA ---
def czas_chlodzenia(T0, T_ot, objetosc_ml, czajnik, progi):
    base_k = 0.002
    k = base_k * (1000 / objetosc_ml)**0.3
    if czajnik == 'otwarty_gwizdek':
        k *= 1.2
    tabela = []
    for T in progi:
        if (T0 >= T_ot and T >= T_ot) or (T0 < T_ot and T <= T_ot):
            t_s = -math.log((T - T_ot)/(T0 - T_ot))/k
            minuty = int(t_s // 60)
            sekundy = int(t_s % 60)
            tabela.append((T, minuty, sekundy))
    return tabela

# --- INTERAKTYWNE WPROWADZANIE ZMIENNYCH ---
print("=== Symulacja chłodzenia wody w czajniku ===")
objetosc_ml = float(input("Podaj objętość wody w ml (np. 500): "))
T0 = float(input("Podaj temperaturę początkową w °C (np. 100): "))
T_ot = float(input("Podaj temperaturę otoczenia w °C (np. 21): "))

# Wybór gwizdka: 'z' = zamknięty, 'o' = otwarty
while True:
    gwizdek = input("Podaj stan gwizdka ('z' = zamknięty, 'o' = otwarty): ").strip().lower()
    if gwizdek == 'z':
        czajnik = 'zakryty'
        break
    elif gwizdek == 'o':
        czajnik = 'otwarty_gwizdek'
        break
    else:
        print("Niepoprawny wybór. Wpisz 'z' lub 'o'.")

# --- Lista progów temperatur od T0 do temperatury otoczenia ---
step = 5  # co ile stopni wyświetlamy
if T0 > T_ot:
    progi = list(range(int(T0), int(T_ot)-1, -step))
else:
    progi = list(range(int(T0), int(T_ot)+1, step))

# --- OBLICZENIA ---
tabela = czas_chlodzenia(T0, T_ot, objetosc_ml, czajnik, progi)

# --- WYŚWIETLENIE WYNIKÓW ---
print("\nTemperatura [°C] | Czas od zagotowania")
print("--------------------------------------")
for T, minuty, sekundy in tabela:
    print(f"{T:>15} | {minuty} min {sekundy} s")

# --- Zatrzymanie okna po zakończeniu (dla .exe w Windows) ---
input("\nNaciśnij Enter, aby zakończyć program...")
