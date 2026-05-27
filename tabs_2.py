import pandas as pd


df = pd.read_csv("coffeeshop_transactions.csv")


print(f"Total de linhas carregadas: {len(df)}")


vendas_por_item = (
    df.groupby("Item Name")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\nQuantidade de vendas por item:")
print(vendas_por_item)


df["Valor Calculado"] = df["Quantity"] * df["Price per Unit"]


vendas_por_staff = (
    df.groupby("Staff ID")["Valor Calculado"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTotal vendido por Staff ID:")
print(vendas_por_staff)


print("\nValor total geral vendido:")
print(df["Valor Calculado"].sum())