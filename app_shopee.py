import streamlit as st
import requests, re

st.set_page_config(page_title="Shopee Video Downloader", page_icon="🛒")
st.title("🛒 Shopee Video Downloader")
st.write("Paste link Shopee Video, langsung download tanpa watermark!")

url = st.text_input("Paste Link Shopee di sini:")

if st.button("🔍 Cari Video"):
    if not url:
        st.warning("Isi dulu linknya min!")
    else:
        with st.spinner("Lagi nyari videonya..."):
            try:
                headers = {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)"}
                r = requests.get(url, headers=headers, timeout=20, allow_redirects=True)
                html = r.text
                # cari link mp4 di halaman
                videos = re.findall(r'https://[^"\']+\.mp4[^"\']*', html)
                videos = list(dict.fromkeys(videos))
                if videos:
                    st.success(f"Ketemu {len(videos)} video!")
                    for i, v in enumerate(videos):
                        st.video(v)
                        st.link_button(f"⬇️ Download Video {i+1}", v)
                else:
                    st.error("Videeonya nggak ketemu. Coba link Shopee Video yang lain, yang dari tombol Share.")
                    st.info("Tips: Buka Shopee > Video > Share > Copy Link")
            except Exception as e:
                st.error(f"Error: {e}")

st.divider()
st.caption("Dibuat oleh Edho Tensei - mataram, Lombok")
