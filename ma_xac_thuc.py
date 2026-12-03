"""Sinh mã xác thực theo bộ đếm cho thiết bị thanh toán MoMo tại cửa hàng (mô hình đơn giản hóa)."""


def otp_value_v1(seed, counter, mod):
    """Giá trị seed mũ counter rồi lấy phần dư khi chia cho mod (counter >= 0, mod >= 1).

    Ý tưởng: dùng đệ quy giảm dần bộ đếm đi 1 ở mỗi bước rồi nhân với seed và lấy dư.
    Độ phức tạp: thời gian O(counter), bộ nhớ phụ O(counter) cho call stack.
    """
    if mod == 1:
        return 0
    if counter == 0:
        return 1
    prev_value = otp_value_v1(seed, counter - 1, mod)
    return (prev_value * (seed % mod)) % mod


def otp_value_v2(seed, counter, mod):
    """Cùng kết quả với otp_value_v1, cài theo giải pháp lũy thừa nhị phân.

    Ý tưởng: dùng vòng lặp tách counter theo từng bit nhị phân, bình phương cơ số và lấy dư.
    Độ phức tạp: thời gian O(log(counter)), bộ nhớ phụ O(1).
    """
    if mod == 1:
        return 0
    result = 1
    base = seed % mod
    while counter > 0:
        if counter % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        counter = counter // 2
    return result


def otp_message(seed, counter, mod):
    """Mã hiển thị 6 chữ số trên thiết bị, dùng giải pháp lũy thừa nhị phân.

    Ý tưởng: kiểm tra dữ liệu đầu vào trước rồi gọi otp_value_v2 và định dạng đủ 6 chữ số.
    Độ phức tạp: thời gian O(log(counter)), bộ nhớ phụ O(1).
    """
    if counter < 0:
        return "Bộ đếm không hợp lệ."
    if mod < 1 or mod > 1000000:
        return "Cấu hình thiết bị không hợp lệ."
    otp_code = otp_value_v2(seed, counter, mod)
    return f"Mã xác thực lần {counter}: {otp_code:06d}"


if __name__ == "__main__":
    print(otp_message(7, 3, 1000000))
    print(otp_message(123457, 10, 999983))
    print(otp_message(123457, 0, 999983))
    print(otp_message(5, 4, 1))
    print(otp_message(123457, -1, 999983))
    print(otp_message(123457, 5000, 999983))
    print(otp_message(123457, 1000000000, 999983))
