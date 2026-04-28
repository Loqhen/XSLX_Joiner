import pandas as pd

# Carica i due file Excel
df1 = pd.read_excel(r'C:\Users\lmauri\Documents\JoinXLSX\input\inventario x GDPR_modificato.xlsx')
df2 = pd.read_excel(r'C:\Users\lmauri\Documents\JoinXLSX\input\Windows_10_out.xlsx')

# Join sui valori della colonna 'ID'
df_merged = pd.merge(df1, df2, on='Endpoint Name', how='outer')  # outer mantiene tutte le righe di entrambi

df_final = df_merged.drop_duplicates(subset=['Endpoint Name'])

# Salva il risultato
df_merged.to_excel(r'C:\Users\lmauri\Documents\JoinXLSX\output\GDPRWIN.xlsx', index=False)
