def calculate_bmi(weight, height):
    return weight / (height ** 2)


def classify_bmi(bmi):
    if bmi < 18.5:
        return 'Gầy'
    if bmi < 25:
        return 'Bình thường'
    return 'Thừa cân'


def main():
    print('Công cụ tính chỉ số BMI thông minh')
    try:
        weight = float(input('Nhập cân nặng (kg): ').strip())
        height = float(input('Nhập chiều cao (m): ').strip())

        bmi = calculate_bmi(weight, height)
        category = classify_bmi(bmi)

        print(f'BMI của bạn là: {bmi:.2f}')
        print(f'Phân loại: {category}')
    except ValueError:
        print('Lỗi: Vui lòng nhập số hợp lệ cho cân nặng và chiều cao.')
    except ZeroDivisionError:
        print('Lỗi: Chiều cao không được bằng 0.')


if __name__ == '__main__':
    main()
