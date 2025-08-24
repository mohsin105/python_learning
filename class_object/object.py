from enum import Enum

class Student:
    id=[]
    def __init__(self,name,level,roll):
        self.name=name
        self.level=level
        self.roll=roll
        self.id=len(Student.id)+1
        Student.id.append(self.id)
        self.marks=[]
    
    def add_mark(self,mark,subject):
        self.mrk={subject:mark}
        self.marks.append(self.mrk)
        print(mark, 'is included to the list to subject ',subject)

    def show_mark(self):
        return self.marks
    
    # def total_marks(self):
    #     total=0
    #     for subj in self.marks:
    #         total+=subj.values()
        
    #     return total


class State(Enum):
    ACTIVE=1
    INACTIVE=0
kabir=Student('kabir',6,11)
# print(kabir.name)
# print(kabir.level)
# print(kabir.roll)
# print(kabir.id)
kabir.add_mark(76,'bangla')
kabir.add_mark(84,'english')
# print(kabir.marks)

# print(len(Student.id))

# print(kabir.total_marks())

sabur=Student('sabur',6,4)
# print(sabur.name)
# print(sabur.level)
# print(sabur.roll)
# print("subur's id is ",sabur.id)

# print(Student.id)

print(State.ACTIVE)
print(State["ACTIVE"]) #same result
print(State.ACTIVE.value)
print(State["ACTIVE"].value)

print(list(State)) #returns a queryset
print(len(State))



