faixa_0_25 = 0
faixa_26_50 = 0
faixa_51_75 = 0
faixa_76_100 = 0

print("Análise de Distribuição Etária - Previdência")
print("Digite um número negativo para encerrar.\n")

while True:
    idade = int(input("Digite a idade do cliente: "))
    if idade < 0:
        break

    if 0 <= idade <= 25:
        faixa_0_25 += 1
    elif 26 <= idade <= 50:
        faixa_26_50 += 1
    elif 51 <= idade <= 75:
        faixa_51_75 += 1
    elif 76 <= idade <= 100:
        faixa_76_100 += 1
    else:
        print("Idade acima de 100 anos não contabilizada nos intervalos.")

print("\n--- Distribuição de Pensionistas ---")
print(f"[0 - 25 anos]:   {faixa_0_25}")
print(f"[26 - 50 anos]:  {faixa_26_50}")
print(f"[51 - 75 anos]:  {faixa_51_75}")
print(f"[76 - 100 anos]: {faixa_76_100}")
