def main():
    tasks = []

    print("Ứng dụng To-do List")
    print("Nhập các công việc cần làm. Nhấn Enter để kết thúc.")

    while True:
        task = input("Công việc mới: ").strip()
        if not task:
            break
        tasks.append(task)

    if not tasks:
        print("Không có công việc nào được nhập.")
        return

    print("\nDanh sách công việc:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

    with open("todo_list.txt", "w", encoding="utf-8") as file:
        for index, task in enumerate(tasks, start=1):
            file.write(f"{index}. {task}\n")

    print("\nĐã lưu danh sách công việc vào todo_list.txt")


if __name__ == "__main__":
    main()
