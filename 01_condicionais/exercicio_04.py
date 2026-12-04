print("Analisando os dados de vendas anuais para os anos de 2024 e 2025.")

vendas_2024 = float(input("Digite a quantidade de vendas em 2024: "))
vendas_2025 = float(input("Digite a quantidade de vendas em 2025: "))

variação = (vendas_2025 - vendas_2024) / vendas_2024 * 100

if variação > 20:
    print(f"A variação percentual das vendas foi de {variação:.2f}%. Sugestão: bonificação para o time de vendas.")
elif variação > 2 and variação <= 20:
    print(f"A variação percentual das vendas foi de {variação:.2f}%. Sugestão: pequena bonificação para o time de vendas.")
elif variação <= 2 and variação >= -10:
    print(f"A variação percentual das vendas foi de {variação:.2f}%. Sugestão: planejamento de políticas de incentivo às vendas.")
else:
    print(f"A variação percentual das vendas foi de {variação:.2f}%. Sugestão: corte de gastos.")