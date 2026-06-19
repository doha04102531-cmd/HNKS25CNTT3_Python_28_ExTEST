class Employee:
    def __init__(self,id,name,salary_day,work_days,allowance):
        self.id=id
        self.name=name
        self.salary_day=salary_day
        self.work_days=work_days
        self.allowance=allowance
        self.total_income=0
        self.income_type=""
        self.calculate_income()
        self.classify_income()

    def calculate_income(self):
        self.total_income=self.salary_day*self.work_days+self.allowance

    def classify_income(self):
        if self.total_income<9000000:
            self.income_type="Thấp"
        elif self.total_income<15000000:
            self.income_type="Trung bình"
        elif self.total_income<30000000:
            self.income_type="Khá"
        else:
            self.income_type="Cao"


class EmployeeManager:
    def __init__(self):
        self.employees=[]

    def input_number(self,msg):
        while True:
            try:
                x=float(input(msg))
                if x>=0:
                    return x
                print("Không được âm")
            except:
                print("Nhập sai dữ liệu")

    def add_employee(self):
        id=input("Mã NV: ")
        for e in self.employees:
            if e.id==id:
                print("Trùng mã NV")
                return

        name=input("Tên: ")
        salary=self.input_number("Lương ngày: ")

        while True:
            days=self.input_number("Ngày công: ")
            if days<=31:
                break
            print("Ngày công 0-31")

        allowance=self.input_number("Phụ cấp: ")

        emp=Employee(id,name,salary,days,allowance)
        self.employees.append(emp)
        print("Thêm thành công")

    def show_all(self):
        if len(self.employees)==0:
            print("Danh sách rỗng")
            return

        print(f"{'Mã':<10}{'Tên':<20}{'Lương':<12}{'Ngày':<10}{'Phụ cấp':<12}{'Thu nhập':<15}{'Loại'}")

        for e in self.employees:
            print(f"{e.id:<10}{e.name:<20}{e.salary_day:<12}{e.work_days:<10}{e.allowance:<12}{e.total_income:<15}{e.income_type}")

    def find_id(self,id):
        for e in self.employees:
            if e.id==id:
                return e
        return None

    def update_employee(self):
        id=input("Nhập mã NV: ")
        e=self.find_id(id)

        if e==None:
            print("Không tìm thấy")
            return

        e.salary_day=self.input_number("Lương mới: ")
        e.work_days=self.input_number("Ngày công mới: ")
        e.allowance=self.input_number("Phụ cấp mới: ")

        e.calculate_income()
        e.classify_income()

        print("Cập nhật thành công")

    def delete_employee(self):
        id=input("Mã NV cần xóa: ")
        e=self.find_id(id)

        if e==None:
            print("Không tìm thấy")
            return

        x=input("Bạn có chắc muốn xóa? Y/N: ")

        if x.lower()=="y":
            self.employees.remove(e)
            print("Đã xóa")
        else:
            print("Đã hủy")

    def search_employee(self):
        key=input("Tên cần tìm: ").lower()
        found=False

        for e in self.employees:
            if key in e.name.lower():
                print(e.id,e.name,e.total_income,e.income_type)
                found=True

        if found==False:
            print("Không tìm thấy nhân viên phù hợp")

    def statistics(self):
        data={"Thấp":0,"Trung bình":0,"Khá":0,"Cao":0}

        for e in self.employees:
            data[e.income_type]+=1

        for k,v in data.items():
            print(k,v,"nhân viên")


def menu():
    manager=EmployeeManager()

    while True:
        print("""
1. Hiển thị danh sách
2. Thêm nhân viên
3. Cập nhật
4. Xóa
5. Tìm kiếm
6. Thống kê
7. Thoát
""")

        choice=input("Chọn: ")

        if choice=="1":
            manager.show_all()
        elif choice=="2":
            manager.add_employee()
        elif choice=="3":
            manager.update_employee()
        elif choice=="4":
            manager.delete_employee()
        elif choice=="5":
            manager.search_employee()
        elif choice=="6":
            manager.statistics()
        elif choice=="7":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý nhân sự!")
            break
        else:
            print("Sai lựa chọn")


menu()