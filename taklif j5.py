# global task list
tasks = []
# adding task function
def add_task(title, priority="normal"):
    """
    اضافه کردن یک وظیفه جدید به لیست

    پارامترها:
    title : str
    عنوان وظیفه که باید وارد بشه
    priority : str, optional
    اولویت وظیفه که مقدار پیشفرض است"normal" 
    و میتواند 
    one of: "low", "normal", "high" 
    باشد

    خروجی:
    None
    """
    task = {"title": title, "priority": priority}
    tasks.append(task)
    print(f"task added: {title} (priority: {priority})")

# get task function
def get_tasks(sort_by):
    """
    نمایش لیست وظایف

    پارامترها:
    sort_by : str, optional
        روش مرنب سازی alphabetical 
        "alphabetical" : مرتب سازی با حروف الفبا
        "priority" : مرتب سازی بر اساس اولویت

    خروجی:
     list
    """
    if sort_by =="priority":
        sorted_task = sorted(tasks, key=lambda x: x["priority"])
    else:
        sorted_task = sorted(tasks, key=lambda x: x["title"])
    for t in sorted_task:
        print(f" {t['title']} (priority: {t['priority']})")
    return sorted_task

# تابع بازگشتی countdown timer 

def countdown_timer(min):
    """
    تابع شمارش معکوسه که زمان داده شده رو تا 0 چاپ میکنه

    پارامترها:
    min : int
    دقیقه باقیمانده

    خروجی:
    None
    فقط مقدارارو چاپ میکنه
    """
    if min < 0:
        return
    print(f"remaining mins : {min}")
    
    # شرط پایان
    if min == 0:
        print("finished")
        return
    
    # فراخوان بازگشت
    return countdown_timer(min - 1)

# نمونه استفاده کد

if __name__ =="__main__":
    add_task("daneshgah raftan")
    add_task("bashgah")
    add_task("code", priority="high")
    add_task("film didan", priority="low")

    print("sorted by (Alphabetical)")
    get_tasks(sort_by="Alphabetical")

    print("sorted by (priority)")
    get_tasks(sort_by="priority")

    print("countdown")
    countdown_timer(10)