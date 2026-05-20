quantity = 0
while quantity <= 0:
    quantity = int(input('vui lòng nhập số nhân sự tháng này: '))
    if quantity <= 0:
        print('[lỗi]')
    else:
        print('[Thành công]')
