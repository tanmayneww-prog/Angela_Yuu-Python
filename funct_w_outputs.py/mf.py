# # class ComplexNumber:
# #     def __init__(self, real,imag ):
# #         self.real = real
# #         self.imag = imag
# # def add_two_complex(c1,c2):
# #     return ComplexNumber(c1.real + c2.real , c1.imag + c2.imag)   

# # def main():
# #     print("Enter two complex numbers : ")
# #     r1 = float(input("Enter real part of first number : "))
# #     i1 = float(input("Enter imag part of first number : "))

# #     r2 = float(input("Enter real part of second number : "))
# #     i2 = float(input("Enter imag part of second number : "))

# #     c1 = ComplexNumber(r1 , i1)
# #     c2 = ComplexNumber(r2 , i2)
# #     result = add_two_complex(c1 , c2)
# #     print("sum=" , result.real , "+" , result.imag , "i")

# # main()



# def student_grade_tracker():
#     students = []
#     n = int(input("enter number of students : "))

#     for _ in range(n):
#         name = input("enter name of student: ")
#         marks = float(input(f"enter marks for {name}: "))
#         students.append({"name" : name , "marks" : marks})

#     total = sum(s["marks"] for s in students)
#     average = total/n
#     topper = max(students , key=lambda s: s["marks"])


#     print("student report")
#     print(f"class average : {average:.2f}")
#     print(f"topper : {topper['name']}) with {topper['marks']} marks")

# if __name__ == "__main__":
#         student_grade_tracker()





class Time:
    def __init__(self,hours , minutes , seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds
    def total_seconds(self):
        return self.hours *3600 + self.minutes * 60 + self.seconds
def main():
    try:
        h = int(input("enter hours: "))
        m = int(input("enter minutes : "))
        s = int(input("enter seconds :")) 
        t = Time(h,m,s)
        print(f"Total_seconds = {t.total_seconds()}")
    except ValueError:
        print("invalid inout.please enter integres only")      
main()        