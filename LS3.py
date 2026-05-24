number_of_rooms = int(input('Nhập số lượng phòng học: '))
if number_of_rooms <= 0:
    print('Số lượng phòng học không hợp lệ')
else:
    for room in range(1, number_of_rooms + 1):
        print(f'\nPhòng {room}: ')
        rows = int(input('Nhập số hàng ghế: '))
        cols = int(input('Nhập số ghế trên mỗi hàng: '))

        if rows <= 0 or cols <= 0:
            print('Dữ liệu phòng không hợp lế. Bỏ qua phòng này')
            continue
        if rows > 10 or cols > 10:
            print('Phòng quá lớn. Dừng nhập liệu')
            break

        for row in range(1, rows + 1):
            for col in range(1, cols + 1):
                print('*', end = ' ')
            print()