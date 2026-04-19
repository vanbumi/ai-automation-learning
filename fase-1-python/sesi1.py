# Materi 1: Tipe Data Penting

# String
nama = "Budi"
kota = "Jember"

# Integer & Float
umur = 25
gaji = 2500

# Boolean
aktif = True
sudah_bayar = False

# Cek tipe data
print(type(nama))  # str
print(type(umur))  # int
print(type(gaji))  # float
print(type(aktif))  # bool

# Materi 2: String Manipuation (sering dipakai di API)

nama_depan = "Arif"  # str
nama_belakang = "Rahman"  # str

# Menggabungkan string
nama_lengkap = nama_depan + " " + nama_belakang
print(nama_lengkap)  # Arif Rahman

# f-string
pesan = f"Hai.. {nama_depan}, {nama_belakang}, Welcome!"
print(pesan)  # Hai.. Arif, Rahman, Welcome!

# Method string yang sering dipakai
email = "  arif@gmail.com "
print(email.strip()) # hapus spasi di awal dan akhir
print(email.strip().upper()) # hapus spasi di awal dan akhir dan ubah menjadi huruf besar
print("arif@gmail.com".split("@")) # ['arif', 'gmail.com']

# Materi 3: if / elif / else

score = 75

if score >= 80:
    print("HOT lead 🔥")
elif score >= 50:
    print("WARM lead ⚡️")
else:
    print("COLD lead 🥶")

# Latihan Sekarang
# Kerjakan ini, jangan copy paste - ketik sendiri:

# Buat program yang:
# 1. Simpan nama kamu di variabel.

nama_lengkap = "Setyo Bumi"

# 2. Simpan umur kamu di variabel.

umur = 20

# 3. Simpan kota kamu di variabel.

kota = "Jember"

# 4. Print dengan f-string: "nama saya [nama_lengkap], umur [] tahun, dan saya berasal dari [kota]"]"

print(f'nama saya {nama_lengkap}, umur {umur} tahun, dan saya berasal dari {kota}') # nama saya Setyo Bumi, umur 20 tahun, dan saya berasal dari Jember.

# 5. Kalau umur >= 18, print "Boleh daftar", kalau umur < 18, print "Belum cukup umur"

print(f"Nama saya {nama_lengkap}")
if umur >= 18:
    print("Boleh daftar")
else:
    print("Belum cukup umur")


