import streamlit as st

st.set_page_config(
    page_title="Matematika Geometri",
    page_icon=":trophy:",
)

with st.sidebar:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("punya elhib-Photoroom.png", width=150)
    st.title("Bangun Datar")
    pilihan = st.selectbox("Pilihan Bangun Datar", ["Persegi", "Persegi Panjang", "Lingkaran", "Segitiga", "Trapesium"])
    st.caption("Dibuat dengan :heart: oleh Elhib Mouly")

match pilihan:
    case "Persegi":
        st.title("Persegi")
        st.markdown("Menghitung `luas` dan `keliling` persegi")
        sisi = st.number_input("Masukkan panjang sisi (cm)")
        if st.button("Hitung", type="primary"):
            luas = sisi * sisi
            keliling = 4 * sisi
            st.success(f"Luas Persegi adalah {luas} dan kelilingnya adalah {keliling}")
            st.balloons()
    case "Persegi Panjang":
        st.title("Persegi Panjang")
        st.markdown("Menghitung `luas` dan `keliling` persegi panjang")
        panjang = st.number_input("Masukkan panjang (cm)")
        lebar = st.number_input("Masukkan lebar (cm)")
        if st.button("Hitung", type="primary"):
            luas = panjang * lebar
            keliling = 2 * (panjang + lebar)
            st.success(f"Luas Persegi Panjang adalah {luas} dan kelilingnya adalah {keliling}")
            st.balloons()
    case "Lingkaran":
        st.title("Lingkaran")
        st.markdown("Menghitung `luas` dan `keliling` lingkaran")
        jari_jari = st.number_input("Masukkan jari-jari (cm)")
        if st.button("Hitung", type="primary"):
            luas = 3.14 * jari_jari ** 2
            keliling = 2 * 3.14 * jari_jari
            st.success(f"Luas Lingkaran adalah {luas} dan kelilingnya adalah {keliling}")
            st.balloons()
    case "Segitiga":
        st.title("Segitiga")
        st.markdown("Menghitung `luas` dan `keliling` segitiga")
        alas = st.number_input("Masukkan alas (cm)")
        tinggi = st.number_input("Masukkan tinggi (cm)")
        sisi1 = st.number_input("Masukkan sisi 1 (cm)")
        sisi2 = st.number_input("Masukkan sisi 2 (cm)")
        sisi3 = st.number_input("Masukkan sisi 3 (cm)")
        if st.button("Hitung", type="primary"):
            luas = 0.5 * alas * tinggi
            keliling = sisi1 + sisi2 + sisi3
            st.success(f"Luas Segitiga adalah {luas} dan kelilingnya adalah {keliling}")
            st.balloons()
    case "Trapesium":
        st.title("Trapesium")
        st.markdown("Menghitung `luas` dan `keliling` trapesium")
        alas1 = st.number_input("Masukkan alas 1 (cm)")
        alas2 = st.number_input("Masukkan alas 2 (cm)")
        tinggi = st.number_input("Masukkan tinggi (cm)")
        sisi1 = st.number_input("Masukkan sisi 1 (cm)")
        sisi2 = st.number_input("Masukkan sisi 2 (cm)")
        if st.button("Hitung", type="primary"):
            luas = 0.5 * (alas1 + alas2) * tinggi
            keliling = alas1 + alas2 + sisi1 + sisi2
            st.success(f"Luas Trapesium adalah {luas} dan kelilingnya adalah {keliling}")
            st.balloons()
    case _:
        st.error("Terjadi kesalahan")