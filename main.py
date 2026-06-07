student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]


# ================= HÀM PHỤ =================

def find_student(records, student_id):
    student_id = student_id.strip().upper()

    for i in range(len(records)):
        if records[i]["student_id"] == student_id:
            return i

    return -1


def get_positive_int(message):
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Vui lòng nhập số nguyên dương!")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập đúng định dạng số!")


# ================= CHỨC NĂNG 1 =================

def display_statements(records):
    print("\n--- SAO KÊ ĐIỂM SỐ ---")

    for index, student in enumerate(records, start=1):

        points = student["current_points"]

        if points < 500:
            status = "Cần tích lũy thêm"
        elif points <= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"

        print(
            f"{index}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Hiện có: {student['current_points']} | "
            f"Đã tiêu: {student['spent_points']} | "
            f"Hoàn trả: {student['refunded_points']} | "
            f"Hệ số: x{student['multiplier']} | "
            f"Trạng thái: {status}"
        )

    print("----------------------")


# ================= CHỨC NĂNG 2 =================

def redeem_rewards(records):
    student_id = input("Nhập mã học viên đổi quà: ")

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    student = records[index]

    points = get_positive_int("Nhập số điểm cần tiêu: ")

    if points > student["current_points"]:
        print("Số dư điểm không đủ để thực hiện giao dịch!")
        return

    student["current_points"] -= points
    student["spent_points"] += points

    print(
        f">> Giao dịch thành công! "
        f"'{student['name']}' đã tiêu {points} điểm. "
        f"Số dư còn lại: {student['current_points']} điểm."
    )


# ================= CHỨC NĂNG 3 =================

def appeal_score(records):
    student_id = input("Nhập mã học viên cần phúc khảo: ")

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    student = records[index]

    refund = get_positive_int("Nhập số điểm hoàn lại: ")

    if refund > student["spent_points"]:
        print("Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
        return

    student["spent_points"] -= refund
    student["current_points"] += refund
    student["refunded_points"] += refund

    print(
        f">> Hoàn điểm thành công! "
        f"'{student['name']}' được cộng lại {refund} điểm."
    )


# ================= CHỨC NĂNG 4 =================

def activate_multiplier(records):
    student_id = input("Nhập mã học viên nhận hệ số: ")

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    student = records[index]

    while True:
        try:
            multiplier = float(
                input("Nhập hệ số nhân mới (1.0 - 3.0): ")
            )

            if 1.0 <= multiplier <= 3.0:
                student["multiplier"] = multiplier

                print(
                    f">> Đã kích hoạt hệ số x{multiplier} "
                    f"cho học viên '{student['name']}'."
                )
                return

            print(
                "Hệ số nhân không hợp lệ. "
                "Chỉ chấp nhận số từ 1.0 đến 3.0"
            )

        except ValueError:
            print(
                "Hệ số nhân không hợp lệ. "
                "Chỉ chấp nhận số từ 1.0 đến 3.0"
            )


# ================= CHỨC NĂNG 5 =================

def grade_assignment(records):
    student_id = input("Nhập mã học viên vừa nộp bài: ")

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    student = records[index]

    base_points = get_positive_int(
        "Nhập số điểm gốc đạt được: "
    )

    actual_points = int(
        base_points * student["multiplier"]
    )

    student["current_points"] += actual_points

    print(
        f">> Hệ số hiện tại của "
        f"'{student['name']}' là x{student['multiplier']}."
    )

    print(
        f">> Điểm thực nhận: {actual_points}."
    )

    print(
        f">> Đã cộng {actual_points} điểm vào tài khoản!"
    )


# ================= MENU =================

def main():
    while True:
        print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")
        print("1. Hiển thị sao kê điểm số")
        print("2. Đổi điểm lấy phần thưởng")
        print("3. Phúc khảo bài thi (Hoàn điểm)")
        print("4. Kích hoạt (Hệ số nhân điểm)")
        print("5. Chấm bài (thêm điểm)")
        print("6. Thoát chương trình")
        print("=====================================================")

        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            display_statements(student_records)

        elif choice == "2":
            redeem_rewards(student_records)

        elif choice == "3":
            appeal_score(student_records)

        elif choice == "4":
            activate_multiplier(student_records)

        elif choice == "5":
            grade_assignment(student_records)

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()