teks = input()

if len(teks) < 4:
    print("Tidak Valid")
else:
    if teks[:2] == teks[-2:]:
        print("Sama")
    else:
        print("Tidak Sama")
