HOC_PHI = 40000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    for l in lop:
        if l["ma"] == ma_lop:
            if len(l["ds_sv"]) < l["si_so"] and ma_sv not in l["ds_sv"]:
                l["ds_sv"].append(ma_sv)
                return True
    return False


def xem_lop():
    tong = 0
    for l in lop:
        so_sv = len(l["ds_sv"])
        print(f'{l["ma"]} - {l["ten"]}: {so_sv}/{l["si_so"]}')
        tong += so_sv * HOC_PHI
    return tong


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    ds = {l["ma"]: l for l in lop}
    if lop_cu not in ds or lop_moi not in ds:
        return False
    cu, moi = ds[lop_cu], ds[lop_moi]
    if ma_sv not in cu["ds_sv"] or ma_sv in moi["ds_sv"] or len(moi["ds_sv"]) >= moi["si_so"]:
        return False
    cu["ds_sv"].remove(ma_sv)
    moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")



