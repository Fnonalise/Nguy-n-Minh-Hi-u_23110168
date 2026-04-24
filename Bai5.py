import matplotlib.pyplot as plt


def main():
    # Dữ liệu tồn kho ban đầu
    inventory = {'Balo': 150, 'Tuixach': 80, 'Vali': 120}

    # Cập nhật thêm mặt hàng mới 'Vi da'
    try:
        vi_da_quantity = int(input("Nhập số lượng cho 'Vi da': ").strip())
        inventory['Vi da'] = vi_da_quantity
    except ValueError:
        print("Số lượng phải là số nguyên. Sử dụng số lượng mặc định 0.")
        inventory['Vi da'] = 0

    # Cập nhật số lượng 'Balo' giảm 30 đơn vị
    inventory['Balo'] -= 30

    # Vẽ biểu đồ tròn
    labels = list(inventory.keys())
    sizes = list(inventory.values())
    plt.figure(figsize=(8, 6))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title('Tỷ trọng tồn kho')
    plt.axis('equal')  # Đảm bảo biểu đồ tròn
    plt.show()


if __name__ == '__main__':
    main()
