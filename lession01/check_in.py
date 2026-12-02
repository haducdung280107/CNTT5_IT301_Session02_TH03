def make_passengers():
    return [
        ["AB123", "Nguyen Minh An", 15],
        ["BK207", "Tran Thu Binh", 23],
        ["CK310", "Le Hoang Cuong", 7],
        ["DN452", "Pham Ngoc Dung", 20],
        ["HV518", "Vu Duc Hung", 28],
        ["QT609", "Do Mai Quynh", 12],
    ]
def chuan_hoa_ma(ma):
    return ma.strip().upper()
def kiem_tra_ma_hop_le(ma):
    ma = chuan_hoa_ma(ma)
    if len(ma) != 5:
        return False
    hai_chu = ma[:2]
    ba_so = ma[2:]
    return hai_chu.isalpha() and hai_chu.isascii() and ba_so.isdigit()
def xem_k_dau(ds_khach, k):
    return ds_khach[:k]
def xem_k_cuoi(ds_khach, k):
    if k >= len(ds_khach):
        return ds_khach[:]
    return ds_khach[-k:]
def them_hanh_khach(ds_khach, ma, ho_ten, hanh_ly):
    ma = chuan_hoa_ma(ma)
    if not kiem_tra_ma_hop_le(ma):
        return False, "Loi: Ma dat cho phai gom 2 chu cai va 3 chu so"
    if not isinstance(ho_ten, str) or ho_ten.strip() == "":
        return False, "Loi: Ho ten khong duoc de trong."
    if isinstance(hanh_ly, bool) or not isinstance(hanh_ly, int) or hanh_ly < 0 or hanh_ly > 40:
        return False, "Loi: Hanh ly phai la so nguyen tu 0 den 40 kg."
    ten_sach = ho_ten.strip()
    vi_tri = len(ds_khach)
    for i in range(len(ds_khach)):
        ma_hien_tai = ds_khach[i][0]
        if ma_hien_tai == ma:
            return False, f"Loi: Ma dat cho {ma} da check-in roi."
        if ma_hien_tai > ma:
            vi_tri = i
            break
    ds_khach.insert(vi_tri, [ma, ten_sach, hanh_ly])
    tong_so = len(ds_khach)
    return True, f"Da check-in {ma} o vi tri {vi_tri + 1}/{tong_so}."
def tim_tuan_tu(ds_khach, ma):
    ma = chuan_hoa_ma(ma)
    so_lan = 0
    for khach in ds_khach:
        so_lan += 1
        if khach[0] == ma:
            return khach, so_lan
    return None, so_lan
def tim_dung_som(ds_khach, ma):
    ma = chuan_hoa_ma(ma)
    so_lan = 0
    for khach in ds_khach:
        so_lan += 1
        if khach[0] == ma:
            return khach, so_lan
        if khach[0] > ma:
            return None, so_lan
    return None, so_lan
def thong_ke_hanh_ly(ds_khach):
    tong_kg = 0
    so_khach_vuot_20 = 0
    for khach in ds_khach:
        kg = khach[2]
        tong_kg += kg
        if kg > 20:
            so_khach_vuot_20 += 1
    return tong_kg, so_khach_vuot_20