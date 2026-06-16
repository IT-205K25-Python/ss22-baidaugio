import logging
# Cấu hình logging hệ thống
logging.basicConfig(
    filename='shipper.log',
    level=logging.INFO, # CHÚ Ý: Mức độ log hiện tại của hệ thống
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

def get_shipping_rate(method: str, distance: int) -> float:
    """Trả về chi phí vận chuyển cơ sở dựa trên phương thức và khoảng cách"""
    logger.info(f"Đang tính phí giao hàng cho phương thức {method} với khoảng cách {distance} km")
    
    if distance <= 0:
        # LOI RUNTIME: Thiếu raise lỗi, chỉ ghi log rồi trả về 0.0 là sai nghiệp vụ
        logger.error("Khoảng cách vận chuyển không được nhỏ hơn hoặc bằng 0")
        raise ValueError("Distance must be positive")

    # Xác định phí cơ sở theo phương thức vận chuyển
    if method == "standard":
        base_rate = 15000
    elif method == "express":
        base_rate = 30000
    elif method == "next_day":
        base_rate = 50000
    else:
        base_rate = 20000
        
    # Phụ thu đường xa nếu khoảng cách từ 20km trở lên
    # LOI LOGIC: Lập trình viên vô tình viết sai công thức tính giá trị cộng dồn
    if distance >= 20:
        base_rate += 10000 # Đúng ra phải là cộng thêm vào phí hiện tại: base_rate += 10000
        
    return base_rate

def calculate_final_shipping(weight: float, distance: int, method: str) -> float:
    """Tính tổng chi phí vận chuyển cuối cùng dựa trên trọng lượng hàng hóa"""
    if weight < 0:
        raise ValueError("Trọng lượng hàng hóa không được âm")
        
    base_rate = get_shipping_rate(method, distance)
    
    # Giả sử phí tăng thêm 2,000đ cho mỗi kg hàng hóa
    total_cost = base_rate + (weight * 2000)
    
    logger.warning(f"Kết quả: Tổng phí vận chuyển = {total_cost}")
    return total_cost

# Khúc code chạy thử của Intern (Sinh viên dùng IDE Debugger để quét qua các dòng này)
if __name__ == "__main__":
    calculate_final_shipping(3.5, 25, "express")   # Case kiểm tra lỗi logic biên (đường xa)
    calculate_final_shipping(2.0, -5, "standard")  # Case kiểm tra lỗi dữ liệu đầu vào

# Yêu cầu 1: Kỹ thuật Debugger & Viết Báo Cáo Phân Tích (5.0 điểm) Không được sửa code trực tiếp ngay từ đầu và không dùng lệnh print(). 
# 1. Sử dụng Conditional Breakpoint Đầu tiên trước khi chạy distance >= 20 thì giá trị base_rate lúc này là 30000 do chạy vào điều kiện
# method == express sau khi vào dòng
# điều kiện distance >= 20 thì base_rate là 10000 vì thỏa mã điều kiện distance = 25 và 25 >= 20 nên base_rate đổi từ 30000 thành 10000
# 2. Debug luồng Logging dòng log logger.info(...) ở đầu hàm không hiển thị ra màn hình Console khi chạy thử là vì bản chất logging 
# ghi lại hành động vào
# file log riêng. Cần thêm tham số filename thêm vào file log và đưa sửa lại level info thì mới có thể thấy được log in ra
# 3. Báo cáo lỗi dòng đang chưa lỗi logic là dòng if distance >= 20: base_rate = 10000 
# Đúng ra phải là cộng thêm vào phí hiện tại: base_rate += 10000
# Lỗi xảy ra do gán lại = 10000 chứ không phải cộng dồn thêm vào base_rate

# Yêu cầu 2: Refactor & Clean Code
# Sửa dòng: base_rate += 10000
# Thêm dòng: filename='shipper.log'
# Sửa: level=logging.WARNING thành level=logging.INFO
