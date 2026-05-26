# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.pop(3)

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)


# sau khi chèn express_orders.insert(0, "GE100-FAST") thì sẽ xuất hiện mã đơn GE100 ở đàu tiên
# express_orders[1] = "GE102-UPDATED" sửa nhầm vì ở trên vừa thêm 1 đơn ở đầu lên index các đơn sau bị dịch chuyển lùi lại 1 số
#  Sau khi chèn GE100 thì Ge102 đang năm ở index 2
# express_orders.pop(3) xóa đúng đơn hàng bị hủy mà
# Không truyền gì vào pop thì sẽ là phần tử cuối cùng của danh sách
# Muốn chương trình cho ra kết quả đúng cần sử vị trí mã đơn hàng , truyền vào giá trị cho pop 