print("--- MO-DUL SANG LOC TIEN PHAU THUAT ---")

tuoi = int(input("Nhap tuoi benh nhan: "))
huyet_ap = int(input("Nhap huyet ap tam thu (mmHg): "))
duong_huyet = int(input("Nhap chi so duong huyet (mg/dL): "))

# kiem tra du lieu am (edge case)
if tuoi < 0 or huyet_ap < 0 or duong_huyet < 0:
    print("Du lieu nhap vao khong hop le")
else:
    # dieu kien y khoa
    check_tuoi = tuoi < 75
    check_huyet_ap = huyet_ap >= 90 and huyet_ap <= 140
    check_duong_huyet = duong_huyet < 150

    # xet duyet tong hop
    if check_tuoi and check_huyet_ap and check_duong_huyet:
        print("KET LUAN: DU DIEU KIEN PHAU THUAT")
    else:
        print("KET LUAN: TU CHOI PHAU THUAT")
        print("Luu y: Benh nhan can dam bao tuoi < 75, huyet ap 90-140, duong huyet < 150")