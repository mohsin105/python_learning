from classes import School,ClassRoom,Subject,Teacher,Student

school=School('ABC','syl')

#Creating and adding Classrooms
eight=ClassRoom('Eight')
nine=ClassRoom('Nine')
ten=ClassRoom('Ten')

school.add_classroom(eight)
school.add_classroom(nine)
school.add_classroom(ten)

#Creating and Adding Student

rahim=Student('Rahim',eight)
karim=Student('Karim',nine)
fahim=Student('Fahim',ten)
hamim=Student('Hamim',ten)

school.student_admission(rahim)
school.student_admission(karim)
school.student_admission(fahim)
school.student_admission(hamim)



#Creating and adding teachers
abul=Teacher('Abul')
babul=Teacher('Babul')
kabul=Teacher('Kabul')

#Creating Subjects

bangla=Subject('Bangla',abul)
physics=Subject("Physics",babul)
chemistry=Subject('Chemistry',kabul)
biology=Subject('Biology',kabul)
#adding teachers
school.add_teacher(bangla,abul)
school.add_teacher(physics,babul)
school.add_teacher(chemistry,kabul)
school.add_teacher(biology,kabul)

#Adding subjects to classroom

eight.add_subject(bangla)
eight.add_subject(physics)
eight.add_subject(chemistry)
nine.add_subject(biology)
nine.add_subject(physics)
nine.add_subject(chemistry)
ten.add_subject(bangla)
ten.add_subject(physics)
ten.add_subject(chemistry)
ten.add_subject(biology)


eight.take_semester_final()
nine.take_semester_final()
ten.take_semester_final()

print(school)