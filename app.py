import streamlit as st

st.set_page_config(page_title="Toko Merchandise K-Pop", page_icon="💜")

st.title("💜 Toko Merchandise K-Pop")

produk = {
    "BTS Album": 3500000,
    "BLACKPINK Lightstick": 1200000,
    "Baby Monster Photocard": 1500000,
    "TWICE Hoodie": 850000,
    "Stray Kids Keychain": 500000,
    "EXO Lightstick": 1700000,
    "NCT 127 Pillow": 650000 
}

st.header("Pilih Merchandise")

barang = st.selectbox("Nama Produk", list(produk.keys()))

jumlah = st.number_input(
    "Jumlah",
    min_value=1,
    value=1,
    step=1
)

harga = produk[barang]
total = harga * jumlah

st.write("### Detail Pembelian")
st.write("Produk :", barang)
st.write(f"Harga : Rp {harga:,}")
st.write("Jumlah :", jumlah)
st.write(f"Total : Rp {total:,}")

st.header("Data Pembeli")

nama = st.text_input("Nama Pembeli")
alamat = st.text_area("Alamat")

if st.button("Checkout"):
    if nama == "" or alamat == "":
        st.warning("Silakan lengkapi data pembeli.")
    else:
        st.success("Pembelian Berhasil!")
        st.write("### Struk Pembelian")
        st.write("Nama :", nama)
        st.write("Alamat :", alamat)
        st.write("Produk :", barang)
        st.write("Jumlah :", jumlah)
        st.write(f"Total Bayar : Rp {total:,}")