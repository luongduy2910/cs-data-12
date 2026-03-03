# Bài tập 1 : Tính Toán Chỉ Số Hiệu Quả (ROI)
print("Bài tập 1 : Tính Toán Chỉ Số Hiệu Quả (ROI)")
chi_phi_dau_tu = 15000
thu_nhap_rong = 20000
chi_so_hieu_qua = (thu_nhap_rong/chi_phi_dau_tu)*100
print("ROI(chỉ số hiệu quả): ", chi_so_hieu_qua)

print("-"*50)

# Bài tập 2: Tính toán số tiền trả góp
print("Bài tập 2: Tính toán số tiền trả góp")
so_tien_vay = 1000000
lai_suat_hang_nam = 12
lai_suat_hang_thang = lai_suat_hang_nam/100/12
so_thang = 24
so_tien_tra_gop_hang_thang = so_tien_vay * (lai_suat_hang_thang * (1 + lai_suat_hang_thang) ** so_thang) / ((1 + lai_suat_hang_thang) ** so_thang - 1)
print("Số tiền cần phải trả góp hằng tháng:", float(so_tien_tra_gop_hang_thang))

print("-"*50)

# Bài tập 3: Chuyển đổi tiền tệ
print("Bài tập 3: Chuyển đổi tiền tệ")
while True:
    try:
        so_tien_usd = float(input("Nhập số tiền USD cần chuyển đổi: "))
        ti_gia = float(input("Nhập tỉ giá USD-VND hiện tại: "))
        if so_tien_usd < 0:
            print("Số tiền USD không thể âm.")
            continue
        elif ti_gia < 0:
            print("Tỉ giá không thể âm.")
            continue
        else:
            # Chuyển đổi tiền tệ 
            so_tien_vnd = so_tien_usd * ti_gia
            print("Số tiền VND: ", so_tien_vnd)
            tiep_tuc = input("Bạn có muốn tiếp tục chuyển đổi. Nhập 'y' nếu có, nhập 'n' nếu không ", )
            tiep_tuc = tiep_tuc.lower()
            if tiep_tuc == "n":
                break
    except ValueError:
        print("Vui lòng nhập số hợp lệ. Vui lòng nhập lại")

print("-"*50)

# Bài toán 4: Chuyển đổi đơn vị 
print("Bài toán 4: Chuyển đổi đơn vị ")
knuts = int(input("Nhập số lượng Knuts: "))
KNUTS_PER_SICKLE = 29
SICKLES_PER_GALLEON = 17
sickles = knuts // KNUTS_PER_SICKLE
remaining_knuts = knuts % KNUTS_PER_SICKLE
galleons = sickles // SICKLES_PER_GALLEON
remaining_sickles = sickles % SICKLES_PER_GALLEON
print(f"{galleons} galleons, {remaining_sickles} sickles, {remaining_knuts} knuts")

print("-"*50)


