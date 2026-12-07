MUC_PHAT = 8000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]


def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb and tb["nguoi_muon"] is None:
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True
    return False


def xem_dang_muon():
    dem = 0
    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(tb["ma"], tb["ten"], tb["nguoi_muon"], tb["so_ngay"])
            dem += 1
    return dem


def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb and tb["nguoi_muon"] is not None:
            so_ngay_tre = max(0, so_ngay_giu - tb["so_ngay"])
            return so_ngay_tre * MUC_PHAT
    return -1


if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
