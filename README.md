# ☕ Projeto de Análise de Dados — Cafeteria Fictícia

## 📌 Sobre o Projeto

Este projeto foi desenvolvido com o objetivo de estudar e praticar conceitos de **Análise de Dados**, utilizando dados de uma cafeteria fictícia armazenados em um arquivo CSV "em parte os dados estarão em ingles para o exercicio do idioma".

Durante o desenvolvimento, foram utilizadas as seguintes ferramentas:

- **Python + Pandas** → Utilizados para limpeza, filtragem, agrupamento e criação de micro tabelas para facilitar a interpretação dos dados.
- **Power BI** → Utilizado para construção de dashboards visuais e análise gráfica das informações.

O projeto teve como foco principal transformar dados brutos em informações úteis para tomada de decisão.

---

# 🛠️ Tecnologias Utilizadas

- Python
- Pandas
- Power BI
- CSV Dataset

---

![alt text](image.png)

---

# 🎯 Objetivos da Análise

Os critérios definidos para análise foram:

1. Identificar quais foram os produtos mais vendidos;
2. Descobrir qual funcionário realizou o maior volume de vendas;
3. Verificar qual foi o método de pagamento mais utilizado pelos clientes regulares e clientes leais.

---

# 📂 Estrutura dos Dados

O conjunto de dados contém informações como:

- ID da transação
- Data e horário
- Produto vendido
- Categoria
- Quantidade
- Preço unitário
- Valor total
- Método de pagamento
- Tipo de cliente
- Funcionário responsável pela venda

---

# 🐍 Processo de Análise com Pandas

O Pandas foi utilizado para:

- Carregar o arquivo CSV;
- Filtrar e agrupar dados;
- Calcular valores totais;
- Criar micro tabelas para facilitar a leitura;
- Gerar insights para os dashboards no Power BI.

## Código Utilizado

```python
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
```

---

# 📊 Micro Tabelas Geradas

## Produtos Mais Vendidos

| Produto | Quantidade Vendida |                            
|---|---:|
| Caffe Latte | 200 |
| Croissant | 180 |
| Cappuccino | 169 |
| Espresso | 145 |
| Cold Brew | 127 |
| Iced Americano | 119 |
| Flat White | 114 |
| Blueberry Muffin | 98 |
| Chai Latte | 90 |
| Bagel with Cream Cheese | 87 |
| Chocolate Croissant | 87 |
| Iced Matcha Latte | 84 |
| ZAvocado Toast | 74 |
| innamon Roll | 56 |
| Macchiato | 53 |
| Iced Latte | 35 |
| Breakfast Sandwich | 34 |

---

<img width="622" height="698" alt="Image" src="https://github.com/user-attachments/assets/62e4ea03-d44c-4f20-9c3c-93aa1f22ad96" />

---
## Funcionários com Maior Volume de Vendas

| Staff ID | Valor Vendido |
|---|---:|
| STF105 | 2099.00 |
| STF101 | 2054.00 |
| STF102 | 1978.25 |
| STF108 | 1897.25 |

---

<img width="597" height="401" alt="Image" src="https://github.com/user-attachments/assets/e2b165c5-c70b-4b0e-bfc4-8b164409063a" />

---
## Método de Pagamento Mais Utilizado

| Tipo de Cliente | Método Mais Utilizado | Quantidade |
|---|---|---:|
| Loyalty | Credit Card | 375 |
| Regular | Credit Card | 475 |

---

<img width="617" height="264" alt="Image" src="https://github.com/user-attachments/assets/bd0ab455-bb11-427e-8656-0215f4b14f53" />

---

# 📈 Insights Obtidos

Com base nas análises realizadas, foi possível observar que:

- O **Caffe Latte** foi o produto mais vendido da cafeteria;
- O funcionário **STF105** apresentou o maior volume total de vendas;
- O método de pagamento mais utilizado tanto por clientes regulares quanto por clientes leais foi o **Cartão de Crédito (Credit Card)**;
- Produtos de bebidas quentes tiveram maior destaque nas vendas gerais;
- O uso de micro tabelas com Pandas facilitou significativamente a interpretação dos dados antes da criação dos dashboards.

---

# 📉 Dashboards no Power BI

Os dashboards desenvolvidos no Power BI permitiram:

- Visualizar tendências de vendas;
- Comparar desempenho entre funcionários;
- Identificar produtos com maior saída;
- Analisar comportamento dos clientes;
- Facilitar a interpretação dos dados de forma visual.

---

# 🚀 Conclusão

Este projeto foi importante para consolidar conhecimentos em:

- Manipulação de dados com Pandas;
- Limpeza e organização de datasets;
- Agrupamento e análise exploratória;
- Criação de dashboards interativos no Power BI;
- Extração de insights a partir de dados reais/simulados.

Além disso, o projeto demonstrou como ferramentas de análise de dados podem transformar informações brutas em dados estratégicos para negócios.

---

# 👨‍💻 Autor

Projeto desenvolvido para fins de estudo e prática em Análise de Dados, Dados meramente ficticios.

