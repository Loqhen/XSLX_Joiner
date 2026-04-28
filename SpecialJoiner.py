import pandas as pd
from thefuzz import process
import os

# Percorsi dei file
file1 = r'C:\Users\lmauri\Documents\JoinXLSX\input\elenco pc e nb DA TENERE AGGIORNATO.xlsx'
file2 = r'C:\Users\lmauri\Documents\JoinXLSX\input\GDPRWIN_modificato_03112025.xlsx'
output_file = r'C:\Users\lmauri\Documents\JoinXLSX\output\merged_out.xlsx'

# Leggi i file Excel
df1 = pd.read_excel(file1)
df2 = pd.read_excel(file2)

# Colonne chiave
col_df1 = 'nome host'
col_df2 = 'Endpoint Name'

# Converti in stringa per sicurezza
df1[col_df1] = df1[col_df1].astype(str)
df2[col_df2] = df2[col_df2].astype(str)

# Lista delle chiavi
keys_df1 = df1[col_df1].tolist()
keys_df2 = df2[col_df2].tolist()

# Creare mappa fuzzy per match parziale
map_match = {}
for key in keys_df1:
    match, score = process.extractOne(key, keys_df2)
    if score >= 80:  # soglia di similarità (puoi modificarla)
        map_match[key] = match
    else:
        map_match[key] = None  # nessun match trovato

# Aggiungi colonna con chiave corrispondente
df1['chiave_match'] = df1[col_df1].map(map_match)

# Merge mantenendo tutte le righe di df1 (tabella più grande)
merged = pd.merge(df1, df2, left_on='chiave_match', right_on=col_df2, how='left')

# ✅ Rimuovi duplicati sulla colonna chiave originale (nome host)
merged = merged.drop_duplicates(subset=[col_df1], keep='first')

# Salva il risultato
os.makedirs(os.path.dirname(output_file), exist_ok=True)
merged.to_excel(output_file, index=False)

print(f"✅ Merge completato! File salvato in: {output_file}")