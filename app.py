import streamlit as st

# ==========================================
# TAJUK APLIKASI
# ==========================================
st.title("🩺 Kalkulator BMI Klinik")
st.write("Masukkan berat dan tinggi untuk mengira Indeks Jisim Badan (BMI).")

# ==========================================
# INPUT PENGGUNA
# ==========================================
berat_input = st.text_input("Berat (kg)", placeholder="Contoh: 60")
tinggi_input = st.text_input("Tinggi (meter)", placeholder="Contoh: 1.65")

# ==========================================
# BUTANG KIRA BMI
# ==========================================
if st.button("Kira BMI"):

    try:
        # Tukarkan input kepada nombor
        berat = float(berat_input)
        tinggi = float(tinggi_input)

        # Pengiraan BMI
        bmi = berat / (tinggi * tinggi)

    except ValueError:
        # Jika pengguna masukkan huruf / nilai bukan nombor
        st.error("❌ Ralat: Sila masukkan nombor yang sah untuk berat dan tinggi.")

    except ZeroDivisionError:
        # Jika tinggi = 0
        st.error("❌ Ralat: Tinggi tidak boleh bernilai 0.")

    except Exception as e:
        # Ralat lain yang tidak dijangka
        st.error(f"❌ Ralat tidak dijangka berlaku: {e}")

    else:
        # Jika pengiraan berjaya
        st.success(f"✅ Nilai BMI anda ialah: {bmi:.2f}")

        # Tentukan kategori BMI
        if bmi < 18.5:
            st.info("Kategori: Kurang berat badan")
        elif bmi < 25:
            st.info("Kategori: Berat badan normal")
        elif bmi < 30:
            st.info("Kategori: Berlebihan berat badan")
        else:
            st.info("Kategori: Obesiti")

    finally:
        # Akan dijalankan sama ada berjaya atau berlaku ralat
        st.info("ℹ️ Sistem selesai memproses permintaan anda.")

# ==========================================
# BAHAGIAN FAIL / REKOD LAMA
# ==========================================
st.divider()

st.subheader("📂 Rekod BMI Lama")

if st.button("Papar Rekod Lama"):

    try:
        # Cuba buka fail rekod
        with open("rekod_pesakit.txt", "r") as fail:
            rekod = fail.read()

        # Paparkan kandungan fail
        st.text_area("Rekod Pesakit", rekod, height=200)

    except FileNotFoundError:
        # Jika fail tidak wujud
        st.warning("⚠️ Fail rekod belum diwujudkan.")

    except Exception as e:
        # Ralat lain
        st.error(f"❌ Ralat ketika membaca fail: {e}")