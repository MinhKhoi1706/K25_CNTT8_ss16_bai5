er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]


def find_patient_index(patients, er_id):
    er_id = er_id.strip().upper()

    for index, patient in enumerate(patients):
        if patient.startswith(er_id + "|"):
            return index

    return -1


def extract_vital_value(vital_string):
    return float(vital_string.split(":")[1])


def input_heart_rate():
    while True:
        hr = input("Nhập nhịp tim HR: ").strip()

        if not hr.isdigit():
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            continue

        hr = int(hr)

        if hr <= 0:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            continue

        return hr


def input_temperature():
    while True:
        temp = input("Nhập nhiệt độ TEMP: ").strip()

        if not temp.replace(".", "", 1).isdigit():
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            continue

        temp = float(temp)

        if temp < 36.5:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            continue

        return temp


def display_dashboard(patients):
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    print("--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")

    for index, patient in enumerate(patients, start=1):
        data = patient.split("|")

        er_id = data[0]
        name = data[1]
        hr = data[2].split(":")[1]
        temp = data[3].split(":")[1]

        print(
            f"{index}. [{er_id}] {name} | Nhịp tim: {hr} bpm | Nhiệt độ: {temp} °C"
        )

    print("-----------------------------------------------------------------")


def admit_patient(patients):
    print("\n--- TIẾP NHẬN CA CẤP CỨU MỚI ---")

    er_id = input("Nhập mã ER: ").strip().upper()

    if er_id == "":
        print("Mã ER không được để trống!")
        return

    if find_patient_index(patients, er_id) != -1:
        print("Mã ca cấp cứu đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()

    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    hr = input_heart_rate()
    temp = input_temperature()

    new_patient = f"{er_id}|{name}|HR:{hr}|TEMP:{temp}"

    patients.append(new_patient)

    print("\nTiếp nhận ca cấp cứu mới thành công!")
    print("Dữ liệu được lưu là:")
    print(new_patient)


def update_vitals(patients):
    print("\n--- CẬP NHẬT LẠI SINH HIỆU ---")

    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    data = patients[index].split("|")

    print(f"Tìm thấy bệnh nhân: {data[1]}")
    print(f"Sinh hiệu hiện tại: {data[2]} | {data[3]}")
    print("Bạn muốn cập nhật:")
    print("1. Nhịp tim HR")
    print("2. Nhiệt độ TEMP")

    choice = input("Chọn loại sinh hiệu: ").strip()

    if choice == "1":
        while True:
            hr = input("Nhập nhịp tim mới: ").strip()

            if not hr.isdigit():
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
                continue

            hr = int(hr)

            if hr <= 0:
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
                continue

            data[2] = f"HR:{hr}"
            patients[index] = "|".join(data)

            print("\nCập nhật nhịp tim thành công!")
            break

    elif choice == "2":
        while True:
            temp = input("Nhập nhiệt độ mới: ").strip()

            if not temp.replace(".", "", 1).isdigit():
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
                continue

            temp = float(temp)

            if temp < 36.5:
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
                continue

            data[3] = f"TEMP:{temp}"
            patients[index] = "|".join(data)

            print("\nCập nhật nhiệt độ thành công!")
            break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")


def trigger_red_alert(patients):
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    critical_patients = []

    for patient in patients:
        data = patient.split("|")

        hr = extract_vital_value(data[2])
        temp = extract_vital_value(data[3])

        if hr > 100 or temp >= 39.0:
            critical_patients.append(patient)

    if len(critical_patients) == 0:
        print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
        return

    print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")

    for index, patient in enumerate(critical_patients, start=1):
        data = patient.split("|")

        hr = data[2].split(":")[1]
        temp = data[3].split(":")[1]

        print(
            f"{index}. [{data[0]}] {data[1]} | HR: {hr} bpm | TEMP: {temp} °C | CẦN XỬ LÝ KHẨN CẤP"
        )

    print("-----------------------------------------------------")
    print(f"Tổng số ca nguy kịch: {len(critical_patients)}")


def discharge_patient(patients):
    print("\n--- XUẤT VIỆN / CHUYỂN KHOA ---")

    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()

    if er_id == "":
        print("Mã ER không được để trống!")
        return

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    patient_name = patients[index].split("|")[1]

    patients.pop(index)

    print(f"Đã chuyển khoa thành công cho bệnh nhân {patient_name}!")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
        print("1. Bảng theo dõi bệnh nhân")
        print("2. Tiếp nhận ca cấp cứu mới")
        print("3. Cập nhật lại sinh hiệu")
        print("4. BÁO ĐỘNG ĐỎ - Lọc bệnh nhân nguy kịch")
        print("5. Xuất viện / Chuyển khoa")
        print("6. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            display_dashboard(er_patients)

        elif choice == "2":
            admit_patient(er_patients)

        elif choice == "3":
            update_vitals(er_patients)

        elif choice == "4":
            trigger_red_alert(er_patients)

        elif choice == "5":
            discharge_patient(er_patients)

        elif choice == "6":
            print("Kết thúc ca trực. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6!")


main()