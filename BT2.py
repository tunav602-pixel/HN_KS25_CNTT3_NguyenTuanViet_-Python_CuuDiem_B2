data = []

def index_in_list(id, data_raw):
    list_id = [id['id_student'] for id in data_raw]
    if id in list_id:
        return list_id.index(id)
    else:
        return -1
    

def sort_level_student(score):
    if score >= 8:
        return "Giỏi"
    elif score >= 6.5:
        return "Khá"
    elif score >= 5:
        return "Trung bình"
    else: 
        return "Yếu"
    

def add_score_student(data_raw):
    while True:
        try:
            add_id = input("Mời bạn nhập id học sinh: ").strip().upper()
            index = index_in_list(add_id, data_raw)
            if index != -1:
                print("Mã học sinh đã tồn tại.")
                return
            
            add_student_name = input("Mời bạn nhập tên học sinh: ").strip().title()

            add_score = float(input("Mời bạn nhập điểm học sinh: "))
            if add_score >= 0 and add_score <= 10:
                break
        except ValueError:
            print("Vui lòng nhập lại kiểu dữ liệu.")

    level = sort_level_student(add_score)

    data_raw.append({
        "id_student" : add_id,
        "name_student": add_student_name,
        "score": add_score,
        "level": level
    })


def show_list(data_raw):
    print("--------------- DANH SÁCH ĐIỂM ---------------")
    for idx in data_raw:
        print("id: {id_student:<20} | Tên học sinh: {name_student:<20} | Điểm: {score:<20} | Học lực: {level}" .format_map(idx))

def count_student(data_raw):
    list_score = [score['score'] for score in data_raw]
    count_target = 0
    for score in list_score:
        if score >= 5 :
            count_target += 1
    print(f"Có {count_target} học sinh đạt điểm >= 5")

def average_score_in_class(data_raw):
    list_score = [score['score'] for score in data_raw]
    average_score_a_class = sum(list_score) / len(list_score)
    return average_score_a_class

def level_class(data_raw):
    average_class = average_score_in_class(data_raw)
    total_level_class = sort_level_student(average_class)
    print(f"Lớp này đạt loại {total_level_class}")

def main():
    while True:
        try:
            choice = int(input('''
------ MENU ------
1. Nhập điểm học sinh
2. Hiển thị danh sách điểm
3. Tính điểm trung bình
4. Đếm số học sinh đạt
5. Xếp loại lớp học
------------------
Mời bạn nhập lựa chọn
'''))
            if choice < 1 or choice > 5:
                print("Menu không tồn tại!")

            match choice:
                case 1:
                    add_score_student(data)

                case 2:
                    show_list(data)

                case 3:
                    level_a_class = average_score_in_class(data)
                    print(f"Điểm trung bình của lớp là: {level_a_class}")

                case 4:
                    count_student(data)

                case 5:
                    level_class(data)

                    

        except ValueError:
            print("Dữ liệu không hợp lệ")
main()





