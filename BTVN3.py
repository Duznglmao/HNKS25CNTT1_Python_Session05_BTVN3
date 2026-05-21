"""
Input: 
số lượng phòng (int)
số hàng (int)
số ghế (int)
Output: Sơ đồ chỗ ngồi bằng dấu * hoặc các thông báo lỗi tương ứng với từng bẫy dữ liệu.

Luồng chương trình:
Bước 1: Nhập số lượng phòng. Nếu số lượng phòng <= 0, 
in thông báo lỗi và dùng lệnh exit() dừng chương trình.
Bước 2: Dùng vòng lặp for chạy từ 1 đến số lượng phòng.
Bước 3: Trong mỗi vòng lặp, nhập số hàng và số ghế.
Bước 4: Nếu số hàng > 10 hoặc số ghế > 10, 
in thông báo lỗi và dùng lệnh break để dừng hẳn vòng lặp.
Bước 5: Nếu số_hàng <= 0 hoặc số_ghế <= 0, 
in thông báo lỗi rồi dùng lệnh continue để bỏ qua vòng lặp này
Bước 6: Nếu dữ liệu hợp lệ, dùng vòng lặp lồng nhau 
(vòng lặp ngoài theo số hàng, vòng lặp trong in số ghế bằng dấu '*') để hiển thị sơ đồ phòng học.
"""
room_count = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
    exit()

for room in range(1, room_count + 1):
    print(f"\n--- Kiểm tra phòng {room} ---")
    row_count = int(input(f"Nhập số hàng ghế của phòng {room}: "))
    seat_count = int(input(f"Nhập số ghế trên mỗi hàng của phòng {room}: "))
    
    if row_count > 10 or seat_count > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu")
        break
        
    if row_count <= 0 or seat_count <= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue
        
    print(f"Sơ đồ chỗ ngồi phòng {room}:")
    for row in range(row_count):
        for seat in range(seat_count):
            print("*", end="")
        print() 