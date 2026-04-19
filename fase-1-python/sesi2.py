# Sesi 2 - List & Dictionary
# Dua struktur data ini yang paling sering kamu temui saat kerja dengan API. Hampir semua response API bentuknya list atau dictionary.

# Materi 1: List

# list = kumpulan data berurutan, pakai []

leads = ["Marcus", "Isabella", "Derek"]

# Akses by index (mulai dari 0)
print(leads[0])  # Marcus
print(leads[-1])  # Derek (index terakhir)

# Tambah & hapus
leads.append("Setyo") # tambah di akhir
leads.remove("Derek") # hapus by value
print(leads) # ['Marcus', 'Isabella', 'Setyo']

# Cek panjang
print(len(leads)) # 3

# Loop list
for lead in leads:
    print(f'Lead: {lead}') # Lead: Marcus
                            # Lead: Isabella
                            # Lead: Setyo


# Materi 2: Dictionary
# Dictionary = data berpasangan key:value, pakai {}

lead = {
    "nama": "Marcus",
    "score": 87,
    "tier": "Hot",
    "aktif": True
}

# Akses value by key
print(lead["nama"]) # Marcus
print(lead["score"]) # 87

# Update value
lead["score"] = 92
print(lead["score"]) # 92

# Tambah key baru
lead["kota"] = "Los Angeles"
print(lead["kota"]) # Los Angeles

# Loop dictionary
for key, value in lead.items():
    print(f'{key}: {value}')

print(lead) # {'nama': 'Marcus', 'score': 92, 'tier': 'Hot', 'aktif': True, 'kota': 'Los Angeles'}




