from flask import Flask, request, render_template_string
import os, re
app = Flask(__name__)
HTML = """
<h1>Shopee Downloader</h1>
<h3>Buatan Min</h3>
<form method="POST">
  <input type="text" name="link" placeholder="Paste link Shopee Video" style="width:300px; padding:10px">
  <br><br>
  <button type="submit" style="padding:10px 20px; background:orange; color:white; border:none">DOWNLOAD</button>
</form>
<p>{{ pesan }}</p>
"""
@app.route("/", methods=["GET", "POST"])
def home():
    pesan = ""
    if request.method == "POST":
        link = request.form.get("link")
        os.system(f'curl -L -s -A "Mozilla/5.0" "{link}" -o halaman.html')
        with open("halaman.html", errors="ignore") as f:
            isi = f.read()
        hasil = list(dict.fromkeys(re.findall(r'https://[^"\\s\\\\]*\\.mp4[^"\\s\\\\]*', isi)))
        if not hasil:
            pesan = "GAGAL: Video disembunyiin Shopee"
        else:
            video_url = max(hasil, key=len)
            os.system(f'wget -O /mnt/LinuxRunnerShared/video-shopee.mp4 "{video_url}"')
            pesan = "BERHASIL! Cek di Files > LinuxRunner > Shared"
    return render_template_string(HTML, pesan=pesan)
app.run(host="0.0.0.0", port=5000)
EOF
