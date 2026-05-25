""" 
    Input: raw_batch: kiểu str , Lựa chọn menu: kiểu str , Đuôi serial cần tìm: kiểu str
    Output: 
    + CN1: Hiển thị chuỗi dữ liệu gốc.
    + CN2: Hiển thị báo cáo kiểm kê
    + CN3: Nếu tìm thấy → in thông tin sản phẩm, Không tìm thấy → thông báo lỗi
    + CN4: "Đóng ca kiểm kho. Chào tạm biệt!"

    Các bước xử lý
    Chức năng 2
    + B1: Tách sản phẩm bằng dấu ;
    + B2: Chuẩn hóa chuỗi bằng strip() và upper()
    + B3: Tách mã bằng dấu -
    + B4: Lấy: loại sản phẩm, quốc gia, năm, serial
    + B5: Chuyển năm
    + B6: Kiểm tra serial
    + B7: Đếm sản phẩm hợp lệ
    + B8: In báo cáo
 """

raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        print(raw_batch)
    elif choice == "2":
        products = raw_batch.split(";")

        valid_count = 0
        total_count = len(products)

        print("\nMÃ SP | XUẤT XỨ | NĂM SX | SERIAL | TRẠNG THÁI")

        for product in products:

            product = product.strip().upper()

            parts = product.split("-")

            product_code = parts[0]
            country = parts[1]
            year = "20" + parts[2]
            serial = parts[3]

            if serial.isdigit():

                status = "Pass"
                valid_count += 1
            else:
                status = "Lỗi Serial - Reject"

            print(product_code, "|", country, "|", year, "|", serial, "|", status)

        print("\nĐã giải mã thành công", valid_count,
              "sản phẩm hợp lệ / Tổng số", total_count, "sản phẩm.")

    elif choice == "3":

        search_serial = input("Nhập 2 số cuối serial cần tìm: ").strip()

        products = raw_batch.split(";")

        found = False

        for product in products:

            product = product.strip().upper()

            parts = product.split("-")

            product_code = parts[0]
            country = parts[1]
            year = "20" + parts[2]
            serial = parts[3]

            if serial[-2:] == search_serial:

                print("\nTÌM THẤY SẢN PHẨM")
                print("Mã SP:", product_code)
                print("Xuất xứ:", country)
                print("Năm SX:", year)
                print("Serial:", serial)

                found = True

        if found == False:
            print("Không tìm thấy sản phẩm phù hợp")

    elif choice == "4":
        print("Đóng ca kiểm kho. Chào tạm biệt!")
        break

    else:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")