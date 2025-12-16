import streamlit as st

st.title("Bit Difference Calculator (Avalanche Effect)")

st.write("Masukkan dua ciphertext dalam format heksadesimal (HEX)")

hex1 = st.text_area("Ciphertext 1 (HEX)")
hex2 = st.text_area("Ciphertext 2 (HEX)")

def count_bit_difference(h1, h2):
    h1 = h1.replace(" ", "")
    h2 = h2.replace(" ", "")
    
    if len(h1) != len(h2):
        return None, None
    
    a = int(h1, 16)
    b = int(h2, 16)
    xor_result = a ^ b
    
    bit_changed = bin(xor_result).count("1")
    total_bits = len(h1) * 4
    
    return bit_changed, total_bits

if st.button("Hitung"):
    if hex1 and hex2:
        bit_changed, total_bits = count_bit_difference(hex1, hex2)
        
        if bit_changed is None:
            st.error("Panjang ciphertext harus sama.")
        else:
            avalanche = (bit_changed / total_bits) * 100
            
            st.success("Hasil Perhitungan")
            st.write(f"Jumlah bit berubah: **{bit_changed} bit**")
            st.write(f"Total bit: **{total_bits} bit**")
            st.write(f"Avalanche Effect: **{avalanche:.2f}%**")
    else:
        st.warning("Mohon isi kedua ciphertext.")
