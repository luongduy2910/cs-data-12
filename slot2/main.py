# Bài tập 1: Tính thưởng cuối năm 
print("Bài tập 1: Tính thưởng cuối năm ")
while True:
    try:
        doanh_thu = float(input("Nhập doanh thu của công ty trong năm: "))
        if doanh_thu < 0:
            print("Doanh thu không thể âm. Vui lòng nhập lại.")
            continue
        if doanh_thu > 1000000: 
            thuong_cuoi_nam = doanh_thu * 0.05
        elif doanh_thu >= 500000:
            thuong_cuoi_nam = doanh_thu * 0.03
        else:
            thuong_cuoi_nam = 0
        # In: Tiền thưởng = [Thưởng] USD
        print("Tiền thưởng = ", thuong_cuoi_nam, "USD")
        tiep_tuc = input("Bạn có muốn tiếp tục tính thưởng cuối năm. Nhập 'y' nếu có, nhập 'n' nếu không ", )
        tiep_tuc = tiep_tuc.lower()
        if tiep_tuc == "n":
            break
    except ValueError:
        print("Vui lòng nhập số hợp lệ. Vui lòng nhập lại.")

print("-"*50)

# Bài tập 2: Phân loại Lợi Nhuận 
print("Bài tập 2: Phân loại Lợi Nhuận ")
while True:
    try:
        loi_nhuan = float(input("Nhập lợi nhuận sau thuế của công ty: "))
        if loi_nhuan < 0:
            print("Lợi nhuận không thể âm. Vui lòng nhập lại.")
            continue
        if loi_nhuan > 100000:
            print("Lợi nhuận cao")
        elif loi_nhuan >= 50000:
            print("Lợi nhuận trung bình")
        else:
            print("Lợi nhuận thấp")
        tiep_tuc = input("Bạn có muốn tiếp tục phân loại lợi nhuận. Nhập 'y' nếu có, nhập 'n' nếu không ", )
        tiep_tuc = tiep_tuc.lower()
        if tiep_tuc == "n":
            break
    except ValueError:
        print("Vui lòng nhập số hợp lệ. Vui lòng nhập lại.")

print("-"*50)

# Bài tập 3: Tính toán chi phí sản xuất
print("Bài tập 3: Tính toán chi phí sản xuất")
while True:
    try:
        so_luong_san_pham = int(input("Nhập số lượng sản phẩm: "))
        if so_luong_san_pham < 0:
            print("Số lượng sản phẩm không thể âm. Vui lòng nhập lại.")
            continue
        chi_phi_co_dinh = 100000000
        chi_phi_bien_doi = 50000 * so_luong_san_pham
        tong_chi_phi = chi_phi_co_dinh + chi_phi_bien_doi
        if tong_chi_phi > 500000000:
            tong_chi_phi *= 0.9
            print("Tổng chi phí sau khi áp dụng giảm giá: ", tong_chi_phi, "VND", "Trạng thái giảm giá: Có (đã giảm giá 10%)")
        else:
            print("Tổng chi phí: ", tong_chi_phi, "VND", "Trạng thái giảm giá: Không")
        tiep_tuc = input("Bạn có muốn tiếp tục tính toán chi phí sản xuất. Nhập 'y' nếu có, nhập 'n' nếu không ", )
        tiep_tuc = tiep_tuc.lower()
        if tiep_tuc == "n":
            break
    except ValueError:
        print("Vui lòng nhập số hợp lệ. Vui lòng nhập lại.")


# Bài tập 4: Phân bổ ngân sách đầu tư 
print("Bài tập 4: Phân bổ ngân sách đầu tư ")
while True:
    try:
        ngan_sach = float(input("Nhập ngân sách B1 của công ty: "))
        chi_phi_a = float(input("Nhập chi phí dự án A: "))
        chi_phi_b = float(input("Nhập chi phí dự án B: "))
        chi_phi_c = float(input("Nhập chi phí dự án C: "))

        phan_bo_a = ngan_sach * 0.4 if chi_phi_a > 50000000 else 0
        phan_bo_b = ngan_sach * 0.3 if chi_phi_b > 30000000 else 0
        phan_bo_c = ngan_sach - (phan_bo_a + phan_bo_b)

        print("Số tiền phân bổ cho dự án A: ", phan_bo_a, "VND")
        print("Số tiền phân bổ cho dự án B: ", phan_bo_b, "VND")
        print("Số tiền phân bổ cho dự án C: ", phan_bo_c, "VND")

        tiep_tuc = input("Bạn có muốn tiếp tục phân bổ ngân sách đầu tư. Nhập 'y' nếu có, nhập 'n' nếu không ", )
        tiep_tuc = tiep_tuc.lower()
        if tiep_tuc == "n":
            break
    except ValueError:
        print("Vui lòng nhập số hợp lệ. Vui lòng nhập lại.")

print("-"*50)

# Bài tập 5: Tính điểm tín dụng 
print("Bài tập 5: Tính điểm tín dụng ")

while True:
    try:
        thu_nhap = float(input("Nhập thu nhập hàng tháng của khách hàng (VND): "))
        thoi_gian_su_dung = float(input("Nhập thời gian sử dụng dịch vụ ngân hàng (năm): "))

        diem_thu_nhap = 50 if thu_nhap > 20000000 else 30 if thu_nhap >= 10000000 else 10
        diem_thoi_gian = 30 if thoi_gian_su_dung > 5 else 20 if thoi_gian_su_dung >= 1 else 10

        tong_diem = diem_thu_nhap + diem_thoi_gian

        if tong_diem >= 70:
            phan_loai = "Tốt"
        elif tong_diem >= 50:
            phan_loai = "Khá"
        else:
            phan_loai = "Yếu"

        print("Tổng điểm tín dụng: ", tong_diem)
        print("Phân loại khách hàng: ", phan_loai)

        tiep_tuc = input("Bạn có muốn tiếp tục tính điểm tín dụng. Nhập 'y' nếu có, nhập 'n' nếu không ", )
        tiep_tuc = tiep_tuc.lower()
        if tiep_tuc == "n":
            break
    except ValueError:
        print("Vui lòng nhập số hợp lệ. Vui lòng nhập lại.")


