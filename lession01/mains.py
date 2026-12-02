from check_in import (
    chuan_hoa_ma,
    kiem_tra_ma_hop_le,
    make_passengers,
    them_hanh_khach,
    thong_ke_hanh_ly,
    tim_dung_som,
    tim_tuan_tu,
    xem_k_cuoi,
    xem_k_dau,
)
def in_mot_khach(stt, khach):
    print(f"{stt}. {khach[0]} | {khach[1]} | {khach[2]} kg")
def xu_ly_chuc_nang_1(ds_khach):
    print("1. Toan bo  2. k nguoi dau  3. k nguoi cuoi")
    chon = input("Chon cach xem: ").strip()
    if chon == "1":
        for i in range(len(ds_khach)):
            in_mot_khach(i + 1, ds_khach[i])
        print(f"Tong: {len(ds_khach)} hanh khach")
    elif chon == "2" or chon == "3":
        nhap_k = input("So hanh khach: ").strip()
        if not nhap_k.isdigit() or int(nhap_k) <= 0:
            print("Loi: So hanh khach phai la so nguyen duong")
            return
        k = int(nhap_k)
        if chon == "2":
            ds_con = xem_k_dau(ds_khach, k)
            for i in range(len(ds_con)):
                in_mot_khach(i + 1, ds_con[i])
        else:
            ds_con = xem_k_cuoi(ds_khach, k)
            bat_dau = len(ds_khach) - len(ds_con) + 1
            for i in range(len(ds_con)):
                in_mot_khach(bat_dau + i, ds_con[i])
    else:
        print("Lua chon khong hop le.")
def xu_ly_chuc_nang_2(ds_khach):
    ma = input("Ma dat cho: ")
    if not kiem_tra_ma_hop_le(ma):
        print("Loi: Ma dat cho phai gom 2 chu cai va 3 chu so")
        return
    ho_ten = input("Ho ten: ")
    nhap_kg = input("Hanh ly ky gui (kg): ").strip()
    hop_le_so = nhap_kg.isdigit() or (nhap_kg.startswith("-") and nhap_kg[1:].isdigit())
    if not hop_le_so:
        print("Loi: Hanh ly phai la so nguyen tu 0 den 40 kg.")
        return
    hanh_ly = int(nhap_kg)
    _, thong_bao = them_hanh_khach(ds_khach, ma, ho_ten, hanh_ly)
    print(thong_bao)
def xu_ly_chuc_nang_3(ds_khach):
    print("1. Tim tuan tu  2. Tim co dung som")
    chon = input("Chon cach tim: ").strip()
    if chon != "1" and chon != "2":
        print("Lua chon khong hop le.")
        return
    ma = input("Ma dat cho: ")
    if not kiem_tra_ma_hop_le(ma):
        print("Loi: Ma dat cho phai gom 2 chu cai va 3 chu so")
        return
    ma_chuan = chuan_hoa_ma(ma)
    if chon == "1":
        ten_cach = "Tim tuan tu"
        khach, so_lan = tim_tuan_tu(ds_khach, ma_chuan)
    else:
        ten_cach = "Tim co dung som"
        khach, so_lan = tim_dung_som(ds_khach, ma_chuan)
    if khach is not None:
        print(f"{ten_cach}: {khach[0]} | {khach[1]} | {khach[2]} kg (so sanh {so_lan} ma).")
    else:
        print(f"{ten_cach}: khong co {ma_chuan} (so sanh {so_lan} ma).")
def xu_ly_chuc_nang_4(ds_khach):
    tong_kg, so_khach_vuot_20 = thong_ke_hanh_ly(ds_khach)
    print(f"Tong hanh ly: {tong_kg} kg")
    print(f"So hanh khach vuot 20 kg: {so_khach_vuot_20}")
def main():
    ds_khach = make_passengers()
    while True:
        print("\n===== VIETJET VJ123 - QUAY CHECK-IN =====")
        print("1. Xem danh sach hanh khach")
        print("2. Check-in hanh khach")
        print("3. Tra cuu ma dat cho")
        print("4. Thong ke hanh ly")
        print("5. Thoat")

        lua_chon = input("Chon chuc nang (1-5): ").strip()
        if lua_chon == "1":
            xu_ly_chuc_nang_1(ds_khach)
        elif lua_chon == "2":
            xu_ly_chuc_nang_2(ds_khach)
        elif lua_chon == "3":
            xu_ly_chuc_nang_3(ds_khach)
        elif lua_chon == "4":
            xu_ly_chuc_nang_4(ds_khach)
        elif lua_chon == "5":
            print("Dong quay check-in. Chuc chuyen bay tot dep!")
            break
        else:
            print("Lua chon khong hop le, vui long nhap so tu 1 den 5.")
if __name__ == "__main__":
    main()