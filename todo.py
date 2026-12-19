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
    done_count = sum(1 for task in tasks if not task["done"])
    print(f"進度：{done_count}/{len(tasks)} 已完成")


def complete_task(index: int) -> None:
    if not isinstance(index, int) or isinstance(index, bool):
        print("編號必須為整數。")
        return
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
        print(f"已完成：{tasks[index - 1]['title']}")
    else:
        print("找不到該編號的事項。")


def delete_task(index: int) -> None:
    if not isinstance(index, int) or isinstance(index, bool):
        print("編號必須為整數。")
        return
    if 1 <= index <= len(tasks):
        removed = tasks.pop(index - 1)
        print(f"已刪除：{removed['title']}")
    else:
        print("找不到該編號的事項，無法刪除。")


if __name__ == "__main__":
    add_task("完成 Git 作業 Step 1")
    add_task("複習 Python 函式")
    complete_task("bad")
    complete_task(1)
    delete_task(99)
    delete_task(2)
    list_tasks()
