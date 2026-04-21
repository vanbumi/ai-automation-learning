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


# Materi 3: List of Dictionary
# List of Dictionary = kumpulan data berpasangan key:value, pakai []

leads = [
    {
        "nama": "Marcus Chunk",
        "score": 87,
        "tier": "Hot",
    },
    {
        "nama": "Isabella Rosyid",
        "score": 62,
        "tier": "Warm",
    },
    {
        "nama": "Derek",
        "score": 28,
        "tier": "Cold",
    }
]

# Loop dan akses setiap lead

for lead in leads:
    print(f'Nama: {lead["nama"]}')
    print(f'Score: {lead["score"]}')
    print(f'Tier: {lead["tier"]}')

# Filter hanya HOT leads

hot_leads = []
for lead in leads:
    if lead["score"] >= 80:
        hot_leads.append(lead)

print(f'Siapa hot leads: {(hot_leads)}')


# Latihan sekarang

# 1. Buat list berisi 3 nama kota favoritmu

listKotaFavorit = ["Surabaya", "Bandung", "Jakarta"]

# 2. Print kota pertama dan terakhir

print(listKotaFavorit[0]) # Surabaya
print(listKotaFavorit[-1]) # Jakarta

# 3. Tambahkan kota baru di akhir dengan append()

listKotaFavorit.append("Bali")
print(listKotaFavorit) # ['Surabaya', 'Bandung', 'Jakarta', 'Bali']

# 4. Buat dictionary untuk 1 lead dengan key: nama, budget, timeline, tier

lead = {
    "nama": "Setyo Bumi",
    "budget": 1000000,
    "timeline": 30,
    "tier": "Hot"
}

# 5. Buat list of dictionary berisi 3 lead

leadsOfDict = [
    {
        "nama": "Joko Budi",
        "budget": 5000000,
        "timeline": 30,
        "tier": "Hot"
    },
    {
        "nama": "Arif Rahman",
        "budget": 3500000,
        "timeline": 20,
        "tier": "Warm"
    },
    {
        "nama": "Brandon Wijaya",
        "budget": 45000000,
        "timeline": 250,
        "tier": "Hot"
    }
]

# Loop dan print: Nama | Budget:

for lead in leadsOfDict:
    print(f'Nama: {lead["nama"]}')
    print(f'Budget: {lead["budget"]}')


# 6. Filter dari list tadi, tampilkan hanya lead yang tiernya "Hot"

hot_leads = []
for lead in leadsOfDict:
    if lead["tier"] == "Hot":
        hot_leads.append(lead)

print(f'Very HOT People: {(hot_leads)}')



