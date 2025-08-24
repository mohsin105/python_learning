import random
class School:
    def __init__(self,name,address):
        self.name=name
        self.address=address
        self.teachers={} #{subject object:teacher object}
        self.classrooms={} #{classroom_name:classroom object}

    def add_classroom(self,classroom):
        self.classrooms[classroom.name]=classroom
    
    def add_teacher(self,subject,teacher):
        self.teachers[subject]=teacher
    
    def student_admission(self,student):
        #student theke tar classroom jano
        classroom_name=student.classroom.name 
        #school er shei classroom e ei student k append koro. 
        self.classrooms[classroom_name].add_student(student)
        #ekhane .append hobe na. 

    @staticmethod
    def calculate_grade(mark): #mark to letter grade
        if mark>=80:
            return 'A+'
        elif mark>=70 and mark<80:
            return 'A'
        elif mark>=60 and mark<70:
            return 'A-'
        elif mark>=50 and mark<60:
            return 'B'
        elif mark>=40 and mark<50:
            return 'C'
        elif mark>=33 and mark<40:
            return 'D'
        else:
            return 'F'

    @staticmethod
    def grade_to_value(grade): #grade to gpa point
        grade_map={'A+':5.00,
                'A':4.50,
                'A-':4.00,
                'B':3.50,
                'C':3.00,
                'D':2.00,
                'F':0.00}
        return grade_map[grade]

    @staticmethod
    def value_to_grade(value): #average letter grade
        if value==5.00:
            return 'A+'
        elif value>=4.00 and value<5.00:
            return 'A'
        elif value>=4.00 and value<4.50:
            return 'A-'
        elif value>=3.50 and value<4.00:
            return 'B'
        elif value>=3.00  and value<3.50:
            return 'C'
        elif value>=2.00 and value<3.00:
            return 'D'
        else:
            return 'F'


    def __repr__(self):
        txt=''
        txt+='-----Classes in this School-----\n'
        for value in self.classrooms.values():
            txt+=f'{value.name}\n'
        #printing all student of each class
        for value in self.classrooms.values():
            txt+=f'Students of Class {value.name}\n'
            for student in value.students:
                txt+=f'{student.name}\n'

        #printing teachers
        txt+=f'----Teachers of this school-----'
        print(txt)
        for sub,teach in self.teachers.items():
            print(f'{teach.name}\t{sub.name}')
        
        #results of all students
        print('Students Results: ------')
        for value in self.classrooms.values():
            for std in value.students:
                for subj,mark in std.marks.items():
                    print(std.name,subj,mark)
                print(std.calculate_final_grade())
        return ''

class ClassRoom:
    def __init__(self,name):
        self.name=name
        self.students=[] #list of student objects in that classroom
        self.subject=[] #list of subject objects in that classroom

    def add_student(self,student):
        roll=len(self.students)+1 #set a roll
        student.id=roll #assign this roll to the student
        self.students.append(student) 

    def add_subject(self,subject):
        self.subject.append(subject)
    
    def take_semester_final(self):
        #take exam of each students for each subjects
        for sub in self.subject:
            sub.exam(self.students)
        #store the final letter grade of each student to 
        #that student object
        for student in self.students:
            student.calculate_final_grade()

class Subject:
    def __init__(self,name,teacher):
        self.name=name
        self.teacher=teacher #teacher object
        self.max_mark=100
        self.pass_mark=33
    
    def exam(self,students): #used by classroom object
        for student in students:
            #ei subject e shob student er marking koro, teacher diye
            #then shei mark ta student er dictionary te 
            #ei subject er against e rakho. 
            mark=self.teacher.evaluate_exam()
            student.marks[self.name]=mark
            student.subject_grade[self.name]=School.calculate_grade(mark)

class Person:
    def __init__(self,name):
        self.name=name
    
class Teacher(Person):
    def __init__(self, name):
        super().__init__(name)
    
    def evaluate_exam(self):
        return random.randint(34,100)
    

class Student(Person):
    def __init__(self, name,classroom):
        self.classroom=classroom
        self.marks={} #{"subject name":mark}
        self.subject_grade={} #{"subject name":grade}
        self.grade=None
        self.__id=None
        super().__init__(name)
    
    def calculate_final_grade(self):
        sum=0
        for grade in self.subject_grade.values():
            point=School.grade_to_value(grade)
            sum+=point
        if sum==0:
            avg_gpa=0.00
        else:
            avg_gpa=sum/len(self.subject_grade)
        self.grade=School.value_to_grade(avg_gpa)
        return f"{self.name}'s Final Grade: {self.grade} with GPA: {avg_gpa}"
        #return korsi cz School __repr__ e print kortesi. okhane jodi
        #call kortam just, then ekhane print korleo hoto, instead of returning


    @property
    def id(self):
        return self.__id
    
    @id.setter
    def id(self,value):
        self.__id=value