# Phân tích 
# Đầu tiên chúng ta cần tạo 1 menu gồm có 5 chức năng dựa trên vòng lặp while và nó kết thúc khi người dùng chọn 5 
# Ở chức năng đầu tiên là nhập dữ liệu và xem báo cáo thống kê 
# Với mỗi sản phẩm chúng ta cần phải hiển thị đúng như yêu cầu như là 
# - Tên shop sau khi loại bỏ khoảng trng đau và cuối
# - Tên sản phẩm sau khi loai bo khoang trang dau va cuoi, viet hoa chu cai đau moi từ
# - Mô tả sản phẩm sau khi loại bo khoảng trang đau và cuoi
# - Độ dai mo tả sản phẩm
# - Danh muc sản phẩm sau khi chuan hoa khoang trang, chuyen hoa thanh chu thường
# - Danh sách từ khoa sau khi chuẩn hóa khoảng trang
# - Số lượng từ khoa tìm kiếm
# - Mô tả sản phẩm đuoc chuyen toàn bo sang chu thường
# - Mô tả sản phẩm đuoc chuyen toàn bộ sang chữ hoa
# Ở chức năng thứ 2 thì chúng ta cần chuẩn hóa tên shop đúng với yêu cầu của đề đưa ra 
# Chức năng 3 thì chúng ta cần kiểm tra mã giảm giá có hợp lệ hay không sau đó in ra thông báo hợp lệ với từng trường hợp 
# Và ở chức năng 4 là yêu cầu người dùng nhập từ khóa tìm kiếm và từ khóa thay thế từ đó in ra số lần xuất hiện và mô tả sau khi thay thế 
# Và cuối cùng là chức năng 5 là kết thúc vòng lặp và chương trình kết thúc 

# Viết code

product_description = ""
discount_codes = ""
while True:
    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")
    choice = input("Nhập lựa chọn: ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue
    match choice:
        case 1:
            shop_name = input("Nhập tên shop: ")
            product_name = input("Nhập tên sản phẩm: ")
            product_description = input("Nhập mô tả sản phẩm: ")
            category = input("Nhập danh mục sản phẩm: ")
            keywords = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")
            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue
            if product_description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue
            clean_shop_name = shop_name.strip()
            clean_product_name = product_name.strip().title()
            clean_description = product_description.strip()
            clean_category = category.strip().lower()
            keyword_result = ""
            keyword_count = 0
            current_keyword = ""
            for char in keywords:
                if char != ",":
                    current_keyword += char
                else:
                    current_keyword = current_keyword.strip()
                    if current_keyword != "":
                        if keyword_result == "":
                            keyword_result = current_keyword
                        else:
                            keyword_result += ", " + current_keyword
                        keyword_count += 1
                    current_keyword = ""
            current_keyword = current_keyword.strip()
            if current_keyword != "":
                if keyword_result == "":
                    keyword_result = current_keyword
                else:
                    keyword_result += ", " + current_keyword
                keyword_count += 1
            print("\n========== BÁO CÁO ==========")
            print(f"Tên shop: {clean_shop_name}")
            print(f"Tên sản phẩm: {clean_product_name}")
            print(f"Mô tả sản phẩm: {clean_description}")
            print(f"Độ dài mô tả: {len(clean_description)}")
            print(f"Danh mục sản phẩm: {clean_category}")
            print(f"Danh sách từ khóa: {keyword_result}")
            print(f"Số lượng từ khóa: {keyword_count}")
            print(f"Mô tả chữ thường: {clean_description.lower()}")
            print(f"Mô tả chữ hoa: {clean_description.upper()}")
        case 2:
            shop_name = input("Nhập tên shop: ")
            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue
            original_shop_name = shop_name
            shop_name = shop_name.strip().lower()
            while "  " in shop_name:
                shop_name = shop_name.replace("  ", " ")
            shop_name = shop_name.replace(" ", "-")
            if not shop_name.startswith("shop-"):
                shop_name = "shop-" + shop_name
            print(f"Tên shop ban đầu: {original_shop_name}")
            print(f"Tên shop chuẩn hóa: {shop_name}")
        case 3:
            discount_code = input("Nhập mã giảm giá: ")
            if discount_code == "":
                print("Mã giảm giá không được rỗng")
            elif " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")
            elif len(discount_code) < 6 or len(discount_code) > 12:
                print("Mã giảm giá phải từ 6 đến 12 ký tự")
            elif discount_code != discount_code.upper():
                print("Mã giảm giá phải viết hoa toàn bộ")
            elif not discount_code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")
            else:
                valid = True
                for char in discount_code:
                    if not char.isalnum():
                        valid = False
                        break
                if valid:
                    print("Mã giảm giá hợp lệ")
                    if discount_codes == "":
                        discount_codes = discount_code
                    else:
                        discount_codes += ", " + discount_code
                    print("Danh sách mã giảm giá hiện tại:")
                    print(discount_codes)
                else:
                    print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
        case 4:
            if product_description.strip() == "":
                print("Chưa có mô tả sản phẩm")
                continue
            find_keyword = input("Nhập từ khóa cần tìm: ")
            replace_keyword = input("Nhập từ khóa thay thế: ")
            clean_description = product_description.strip()
            if find_keyword in clean_description:
                count_keyword = clean_description.count(find_keyword)
                new_description = clean_description.replace(
                    find_keyword,
                    replace_keyword
                )
                print(f"Số lần xuất hiện của từ khóa: {count_keyword}")
                print("Mô tả sau khi thay thế:")
                print(new_description)
                product_description = new_description
            else:
                print("Không tìm thấy từ khóa trong mô tả sản phẩm")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")