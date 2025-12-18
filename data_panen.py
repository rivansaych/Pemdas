# Data panen
data_panen = {
    'lokasi1': {
        'nama_lokasi': 'Kebun A',
        'hasil_panen': {
            'padi': 1200,
            'jagung': 800,
            'kedelai': 500
        }
    },
    'lokasi2': {
        'nama_lokasi': 'Kebun B',
        'hasil_panen': {
            'padi': 1500,
            'jagung': 900,
            'kedelai': 450
        }
    },
    'lokasi3': {
        'nama_lokasi': 'Kebun C',
        'hasil_panen': {
            'padi': 1100,
            'jagung': 750,
            'kedelai': 600
        }
    },
    'lokasi4': {
        'nama_lokasi': 'Kebun D',
        'hasil_panen': {
            'padi': 1300,
            'jagung': 850,
            'kedelai': 550
        }
    },
    'lokasi5': {
        'nama_lokasi': 'Kebun E',
        'hasil_panen': {
            'padi': 1400,
            'jagung': 950,
            'kedelai': 480
        }
    }
}

# ===============================
# 1. Menampilkan seluruh data
# ===============================
print("=== Seluruh Data Panen ===")
for lokasi, info in data_panen.items():
    print(f"{lokasi} - {info['nama_lokasi']}")
    for tanaman, jumlah in info['hasil_panen'].items():
        print(f"  {tanaman}: {jumlah}")

# ===============================
# 2. Jagung lokasi2
# ===============================
jagung_lokasi2 = data_panen['lokasi2']['hasil_panen']['jagung']
print("\nJumlah hasil panen jagung lokasi2:", jagung_lokasi2)

# ===============================
# 3. Nama lokasi3
# ===============================
nama_lokasi3 = data_panen['lokasi3']['nama_lokasi']
print("Nama lokasi dari lokasi3:", nama_lokasi3)

# ===============================
# 4. Variabel padi & kedelai
# ===============================
padi_lokasi = {}
kedelai_lokasi = {}

for lokasi, info in data_panen.items():
    padi_lokasi[lokasi] = info['hasil_panen']['padi']
    kedelai_lokasi[lokasi] = info['hasil_panen']['kedelai']

print("\nData Padi per Lokasi:", padi_lokasi)
print("Data Kedelai per Lokasi:", kedelai_lokasi)

# ===============================
# 5. Percabangan perhatian khusus
# ===============================
print("\n=== Status Lokasi ===")
for lokasi, info in data_panen.items():
    padi = info['hasil_panen']['padi']
    jagung = info['hasil_panen']['jagung']

    if padi > 1300 or jagung > 800:
        print(f"{info['nama_lokasi']} memerlukan perhatian khusus")
    else:
        print(f"{info['nama_lokasi']} dalam kondisi baik")
