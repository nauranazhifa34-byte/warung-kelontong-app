import streamlit as st

# Konfigurasi halaman agar pas dan responsif saat dibuka di HP
st.set_page_config(page_title="Warung Kelontong", page_icon="🏪", layout="centered")

# Custom CSS untuk menyamakan desain dengan gambar asli
st.markdown("""
    <style>
    .main { background-color: #f5f5f5; }
    .header-box {
        text-align: center;
        font-size: 26px;
        font-weight: bold;
        color: #c0392b;
        margin-bottom: 5px;
        text-transform: uppercase;
    }
    .banner-box {
        background-color: #c0392b;
        color: white;
        text-align: center;
        font-size: 20px;
        font-weight: bold;
        padding: 10px;
        border-radius: 5px;
        margin-bottom: 20px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .product-row {
        padding: 12px 5px;
        border-bottom: 1px solid #ddd;
    }
    </style>
""", unsafe_allow_html=True)

# Header Utama Toko
st.markdown('<div class="header-box">🏪 WARUNG KELONTONG <br> BERKAH JAYA</div>', unsafe_allow_html=True)
st.markdown('<div class="banner-box">MAKANAN & KEBUTUHAN</div>', unsafe_allow_html=True)

# DATA PRODUK (Sesuai Laporan Arus Kas Warung Kelontong)
produk_data = {
    "Indomie Goreng (pcs)": (3500, "8901234100017"),
    "Gula Pasir (kg)": (16000, "8901234200018"),
    "Telur Ayam (kg)": (30000, "8901234300019"),
    "Mie Sedaap (pcs)": (3400, "8901234400010"),
    "Minyak Goreng (liter)": (19500, "8901234500011"),
    "Tepung Terigu (kg)": (11500, "8901234600012"),
    "Beras (kg)": (14500, "8901234700013"),
    "Sarden Kaleng (pcs)": (11500, "8901234800014"),
    "Sabun Cuci Piring (pcs)": (9500, "8901234900015"),
    "Deterjen (pcs)": (11500, "8901235000016"),
    "Minyak Kayu Putih (pcs)": (17000, "8901235100017"),
    "Susu UHT (pcs)": (8000, "8901235200018"),
    "Snack Chitato (pcs)": (12000, "8901235300019"),
    "Kopi Sachet (pcs)": (2000, "8901235400010"),
    "Shampo Sachet (pcs)": (1500, "8901235500011")
}

# Membuat Header Tabel tiruan
col_h1, col_h2, col_h3 = st.columns([2.5, 1.5, 1])
with col_h1:
    st.markdown("**Nama Produk**")
with col_h2:
    st.markdown("**Harga**")
with col_h3:
    st.markdown("**Jumlah**")
st.markdown("<hr style='margin: 0 0 10px 0; border: 1px solid #000;'>", unsafe_allow_html=True)

# Penampung keranjang belanja
keranjang = {}

# Looping memunculkan barang
for produk, (harga, barcode) in produk_data.items():
    col1, col2, col3 = st.columns([2.5, 1.5, 1])
    
    with col1:
        st.markdown(f"**{produk}**<br><span style='font-size:11px; color:gray;'>BC: {barcode}</span>", unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"Rp {harga:,}")
        
    with col3:
        jumlah = st.number_input("", min_value=0, max_value=99, value=0, key=barcode, label_visibility="collapsed")
        if jumlah > 0:
            keranjang[produk] = {"jumlah": jumlah, "harga": harga, "barcode": barcode}
            
    st.markdown("<div class='product-row'></div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Tombol aksi Hitung Nota Total di bagian bawah
st.markdown("### 🛒 Ringkasan Nota Belanja")
if st.button("Hitung Total Belanja", type="primary", use_container_width=True):
    if keranjang:
        total_bayar = 0
        st.markdown("---")
        for item, detail in keranjang.items():
            subtotal = detail["jumlah"] * detail["harga"]
            total_bayar += subtotal
            st.write(f"🔹 **{item}** — {detail['jumlah']}x = Rp {subtotal:,}")
        
        st.markdown(f"### **Total Pembayaran: Rp {total_bayar:,}**")
        st.success("Nota berhasil dihitung! Silakan konfirmasi ke kasir untuk pembayaran.")
    else:
        st.warning("Keranjang Anda masih kosong. Silakan isi jumlah pada produk terlebih dahulu.")