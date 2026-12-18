import os, re, subprocess, sys

link = input("Paste link Shopee Video-nya: ")
print("Lagi ngintip isi video...")

# Download halaman-nya dulu
os.system(f'curl -L -s -A "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)" "{link}" -o halaman.html')

# Cari link mp4 di dalamnya
with open("halaman.html", errors="ignore") as f:
    isi = f.read()

# Cari semua link mp4 / video
hasil = re.findall(r'https://[^"\s\\]*\.mp4[^"\s\\]*', isi)
hasil = list(dict.fromkeys(hasil))

if not hasil:
    print("GAGAL: Video-nya disembunyiin Shopee, gak ketemu link mp4-nya")
    print("Coba pake cara Screen Record aja min, itu paling ampuh")
    sys.exit()

print(f"Ketemu {len(hasil)} video! Download yang paling gede...")
# Ambil yang paling panjang biasanya kualitas paling bagus
video_url = max(hasil, key=len)
print(video_url)
os.system(f'wget -O video-shopee.mp4 "{video_url}"')
print("BERHASIL BENERAN! File: video-shopee.mp4")
