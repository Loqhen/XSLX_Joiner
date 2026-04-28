import pandas as pd
from thefuzz import process
import os

# Percorsi dei file
file1 = r'C:\Users\lmauri\Documents\JoinXLSX\input\Inventario_GDPR_final_v2.xlsx'
file2 = r'C:\Users\lmauri\Documents\JoinXLSX\input\GDPRWIN_modificato_03112025.xlsx'
output_file = r'C:\Users\lmauri\Documents\JoinXLSX\output\merged_out.xlsx'

# Leggi i file Excel
df1 = pd.read_excel(file1)
df2 = pd.read_excel(file2)

# Colonne chiave
col_df1 = 'nome host'
col_df2 = 'Endpoint Name'

# Normalizza nomi colonne
df1.columns = df1.columns.str.strip()
df2.columns = df2.columns.str.strip()

# Converti in stringa
df1[col_df1] = df1[col_df1].astype(str)
df2[col_df2] = df2[col_df2].astype(str)

# Liste chiavi
keys_df1 = df1[col_df1].tolist()
keys_df2 = df2[col_df2].tolist()

# Mappa fuzzy
map_match = {}
for key in keys_df1:
    match, score = process.extractOne(key, keys_df2)
    if score >= 80:  # soglia di similarità
        map_match[key] = match
    else:
        map_match[key] = None

# Aggiungi colonna L con chiave corrispondente
df1['Colonna_L'] = df1[col_df1].map(map_match)

# Trova chiavi di df2 non abbinate
matched_values = set(map_match.values()) - {None}
unmatched_keys = [k for k in keys_df2 if k not in matched_values]

# Per ogni chiave non abbinata, aggiungi una riga con colonne df1 vuote e Colonna_L valorizzata
for key in unmatched_keys:
    empty_row = {col: None for col in df1.columns}
    empty_row['Colonna_L'] = key
    df1 = pd.concat([df1, pd.DataFrame([empty_row])], ignore_index=True)

# Rimuovi duplicati su nome host (mantieni la prima)
df1 = df1.drop_duplicates(subset=[col_df1], keep='first')

# Salva risultato
os.makedirs(os.path.dirname(output_file), exist_ok=True)
df1.to_excel(output_file, index=False)

print(f"✅ Join completato! File salvato in: {output_file}")