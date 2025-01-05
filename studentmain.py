from students import *

arham=Student("arham",29235,"Iba@11155")


if arham.authenticate():

    max_courselimt=20
    index=0
    while index<max_courselimt:

      choice=arham.menue()
      if int(choice)==1:
        arham.view_grades()
      elif int(choice)==2:
        arham.view_courses()
      elif int(choice)==3:
          coursename=input("enter the course to be added ")
          grade=input("enter the grade of the course ")
          credithour=input("enter the number of credit hours of the course ")
          arham.add_course(coursename,grade,credithour)

          index=index+1
      elif int(choice)==4:
          coursename=input("enter the course to be dropped ")
          arham.drop_course(coursename)
          index=index-1
      elif int(choice)==5:
        arham.gpa_calculator()

      elif int(choice)==6:
          print("logging out....")
          break
      else:
          print("invalid choice.TRY AGAIN")



