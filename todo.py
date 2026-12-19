tasks = []


def add_task(title: str) -> None:
    cleaned = title.strip()
    if not cleaned:
        print("請輸入待辦事項內容。")
        return
    tasks.append({"title": cleaned, "done": False})
    print(f"已新增：{cleaned}")


def list_tasks() -> None:
    if not tasks:
        print("目前沒有待辦事項。")
        return
    for i, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{i}. [{mark}] {task['title']}")


if __name__ == "__main__":
    add_task("完成 Git 作業 Step 1")
    add_task("複習 Python 函式")
    list_tasks()
