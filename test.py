input = [4, -1, 2, 2, 7, -3, 5]

# case 1
positif = [x for x in input if x >= 0]

# case 2
urut = sorted(positif)

# case 3
unik = list(dict.fromkeys(urut))  # agar urut

# case 4
total_selisih = sum(abs(unik[i] - unik[i-1]) for i in range(1, len(unik)))

print("Hasil akhir:", unik)
print("Jumlah selisih absolut:", total_selisih)

