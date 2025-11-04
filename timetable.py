import random
import mysql.connector as msc
def AddTeacher():


  id = int(input("Enter teacher id:- "))
  n = input("Enter teacher name:- ")
  s = input("Enter subject:- ")
  p = input("Enter post:- ")
  sal = int(input("Enter salary:- "))
  if sal <= 75000:
    cl1 = int(input("Enter class teaching 1:- "))
    cl2=int(input("Enter class teaching 2:- "))
  else: print("salary does not belong to the range")
  d = msc.connect(host="localhost", user="root",password="root", database="Time_table_arrangement")
  c = d.cursor()
  c.execute("insert into teacher_details values ({},'{}','{}','{}',{},{},{})".format(id, n, s, p, sal, cl1,cl2))
  d.commit()   
  print("We welcome our new teacher:)")                                                                                              
def DelTeacher():
  try:
    idd = int(input("Enter teacher id:-"))
    d = msc.connect(host="localhost", user="root",
                    password="root", database="Time_table_arrangement")
    c = d.cursor()
    c.execute("delete from teacher_details where id={}".format(idd))
    d.commit()
  except ValueError:
    print("Enter appropriate values")
  except:
    print("An unexpected error occured")


def AddClass():
  try:
    cl = int(input("Enter class:- "))
    clt = input("Enter classtype:- ")
    sub1 = input("Enter main subject 1:- ")
    sub2 = input("Enter main subject 2:- ")
    sub3 = input("Enter main subject 3:- ")
    sub4 = input("Enter main subject 4:- ")
    sub5 = input("Enter main subject 5:- ")
    per = int(input("Enter no. of periods:- "))
    d = msc.connect(host="localhost", user="root",
                    password="root", database="Time_table_arrangement")
    c = d.cursor()
    c.execute("insert into student_details values ({},'{}','{}','{}','{}','{}','{}','{}')".format(
        cl, clt, sub1, sub2, sub3, sub4, sub5,per))
    d.commit()
  except ValueError:
    print("Enter appropriate values")
  except:
    print("An unexpected error occured")
def DelClass():
  try:
    cld = int(input("Enter class:- "))
    d = msc.connect(host="localhost", user="root",
                    password="root", database="Time_table_arrangement")
    c = d.cursor()
    c.execute(
        "delete from student_details where Class={}".format(cld))
    d.commit()
  except ValueError:
    print("Enter appropriate values")
  except:
    print("An unexpected error occured")


def GenTT():
  d = msc.connect(host="localhost", user="root",
                  password="root", database="Time_table_arrangement")
  c = d.cursor()
  cle = int(input("Enter class:- "))


  c.execute("Select sub1 from student_details where cl={} ".format(cle))
  if cle == 10:


    a = c.fetchall()
    c.execute("Update l10 set P1='{}'".format('Tam'))
    l = ["Math", "SS", "Eng","Sci"]
    x1 = random.randint(0, 3)
    c.execute("Update l10 set P2='{}' where day='monday'".format(l[x1]))
    x2 = random.randint(0, 3)
    c.execute("Update l10 set P3='{}' where day='monday'".format(l[x2]))
    x3 = random.randint(0, 3)
    c.execute("Update l10 set P4='{}' where day='monday'".format(l[x3]))
    x4 = random.randint(0, 3)
    c.execute("Update l10 set P5='{}' where day='monday'".format(l[x4]))
    x5 = random.randint(0, 3)
    c.execute("Update l10 set P6='{}' where day='monday'".format(l[x5]))
    x6 = random.randint(0, 3)
    c.execute("Update l10 set P7='{}' where day='monday'".format(l[x6]))
    x7 = random.randint(0, 3)
    c.execute("Update l10 set P8='{}' where day='monday'".format(l[x7]))
    x8 = random.randint(0, 3)
    
    c.execute("Update l10 set P2='{}' where day='tuesday'".format(l[x8]))
    x9 = random.randint(0, 3)
    c.execute("Update l10 set P3='{}' where day='tuesday'".format(l[x9]))
    x10 = random.randint(0, 3)
    c.execute("Update l10 set P4='{}' where day='tuesday'".format(l[x10]))
    x11 = random.randint(0, 3)
    c.execute("Update l10 set P5='{}' where day='tuesday'".format(l[x11]))
    x12 = random.randint(0, 3)
    c.execute("Update l10 set P6='{}' where day='tuesday'".format(l[x12]))
    x13 = random.randint(0, 3)
    c.execute("Update l10 set P7='{}' where day='tuesday'".format(l[x13]))
    x14 = random.randint(0, 3)
    c.execute("Update l10 set P8='{}' where day='tuesday'".format(l[x14]))
    
    x15 = random.randint(0, 3)
    c.execute("Update l10 set P2='{}' where day='wednesday'".format(l[x15]))
    x16 = random.randint(0, 3)
    c.execute("Update l10 set P3='{}' where day='wednesday'".format(l[x16]))
    x17 = random.randint(0, 3)
    c.execute("Update l10 set P4='{}' where day='wednesday'".format(l[x17]))
    x18 = random.randint(0, 3)
    c.execute("Update l10 set P5='{}' where day='wednesday'".format(l[x18]))
    x19 = random.randint(0, 3)
    c.execute("Update l10 set P6='{}' where day='wednesday'".format(l[x19]))
    x20 = random.randint(0, 3)
    c.execute("Update l10 set P7='{}' where day='wednesday'".format("CCA"))
    x21 = random.randint(0, 3)
    c.execute("Update l10 set P8='{}' where day='wednesday'".format("CCA"))
    
    x22 = random.randint(0, 3)
    c.execute("Update l10 set P2='{}' where day='thursday'".format(l[x22]))
    x23 = random.randint(0, 3)
    c.execute("Update l10 set P3='{}' where day='thursday'".format(l[x23]))
    x24 = random.randint(0, 3)
    c.execute("Update l10 set P4='{}' where day='thursday'".format(l[x24]))
    x25 = random.randint(0, 3)
    c.execute("Update l10 set P5='{}' where day='thursday'".format(l[x25]))
    x26 = random.randint(0, 3)
    c.execute("Update l10 set P6='{}' where day='thursday'".format(l[x26]))
    x27 = random.randint(0, 3)
    c.execute("Update l10 set P7='{}' where day='thursday'".format(l[x27]))
    x28 = random.randint(0, 3)
    c.execute("Update l10 set P8='{}' where day='thursday'".format(l[x28]))
    
    x29 = random.randint(0, 3)
    c.execute("Update l10 set P2='{}' where day='friday'".format(l[x29]))
    x30 = random.randint(0, 3)
    c.execute("Update l10 set P3='{}' where day='friday'".format(l[x30]))
    x31 = random.randint(0, 3)
    c.execute("Update l10 set P4='{}' where day='friday'".format(l[x31]))
    x32 = random.randint(0, 3)
    c.execute("Update l10 set P5='{}' where day='friday'".format(l[x32]))
    x33 = random.randint(0, 3)
    c.execute("Update l10 set P6='{}' where day='friday'".format(l[x33]))
    x34 = random.randint(0, 3)
    c.execute("Update l10 set P7='{}' where day='friday'".format(l[x34]))
    x35 = random.randint(0, 3)
    c.execute("Update l10 set P8='{}' where day='friday'".format(l[x35]))
    
    
    d.commit()
    print("Generated")
    print("---------")
  elif cle == 11 :
    d1 = msc.connect(host="localhost", user="root",
                     password="root", database="Time_table_arrangement")
    c1 = d1.cursor()
    m = ["Phy", "Chem", "Eng","Bio/cs"]
    c1.execute("Update l11 set P1='{}' ".format("Math/cs"))
    y1 = random.randint(0, 3)
    c1.execute("Update l11 set P2='{}' where day='monday'".format(m[y1]))
    y2 = random.randint(0, 3)
    c1.execute("Update l11 set P3='{}' where day='monday'".format(m[y2]))
    y3 = random.randint(0, 3)
    c1.execute("Update l11 set P4='{}' where day='monday'".format(m[y3]))
    y4 = random.randint(0, 3)
    c1.execute("Update l11 set P5='{}' where day='monday'".format(m[y4]))
    y5 = random.randint(0, 3)
    c1.execute("Update l11 set P6='{}' where day='monday'".format(m[y5]))
    y6 = random.randint(0, 3)
    c1.execute("Update l11 set P7='{}' where day='monday'".format(m[y6]))
    y7 = random.randint(0, 3)
    c1.execute("Update l11 set P8='{}' where day='monday'".format(m[y7]))
   
    y8 = random.randint(0, 3)
    c1.execute("Update l11 set P2='{}' where day='tuesday'".format(m[y8]))
    y9 = random.randint(0, 3)
    c1.execute("Update l11 set P3='{}' where day='tuesday'".format(m[y9]))
    y10 = random.randint(0, 3)
    c1.execute("Update l11 set P4='{}' where day='tuesday'".format(m[y10]))
    y11 = random.randint(0, 3)
    c1.execute("Update l11 set P5='{}' where day='tuesday'".format(m[y11]))
    y12 = random.randint(0, 3)
    c1.execute("Update l11 set P6='{}' where day='tuesday'".format(m[y12]))
    y13 = random.randint(0, 3)
    c1.execute("Update l11 set P7='{}' where day='tuesday'".format(m[y13]))
    y14 = random.randint(0, 3)
    c1.execute("Update l11 set P8='{}' where day='tuesday'".format(m[y14]))
  
    y15 = random.randint(0, 3)
    c1.execute("Update l11 set P2='{}' where day='wednesday'".format(m[y15]))
    y16 = random.randint(0, 3)
    c1.execute("Update l11 set P3='{}' where day='wednesday'".format(m[y16]))
    y17 = random.randint(0, 3)
    c1.execute("Update l11 set P4='{}' where day='wednesday'".format(m[y17]))
    y18 = random.randint(0, 3)
    c1.execute("Update l11 set P5='{}' where day='wednesday'".format(m[y18]))
    y19 = random.randint(0, 3)
    c1.execute("Update l11 set P6='{}' where day='wednesday'".format(m[y19]))
    y20 = random.randint(0, 3)
    c1.execute("Update l11 set P7='{}' where day='wednesday'".format(m[y20]))
    y21 = random.randint(0, 3)
    c1.execute("Update l11 set P8='{}' where day='wednesday'".format(m[y21]))
    
    y22 = random.randint(0, 3)
    c1.execute("Update l11 set P2='{}' where day='thursday'".format(m[y22]))
    y23 = random.randint(0, 3)
    c1.execute("Update l11 set P3='{}' where day='thursday'".format(m[y23]))
    y24 = random.randint(0, 3)
    c1.execute("Update l11 set P4='{}' where day='thursday'".format(m[y24]))
    y25 = random.randint(0, 3)
    c1.execute("Update l11 set P5='{}' where day='thursday'".format(m[y25]))
    y26 = random.randint(0, 3)
    c1.execute("Update l11 set P6='{}' where day='thursday'".format(m[y26]))
    y27 = random.randint(0, 3)
    c1.execute("Update l11 set P7='{}' where day='thursday'".format(m[y27]))
    y28 = random.randint(0, 3)
    c1.execute("Update l11 set P8='{}' where day='thursday'".format(m[y28]))
   
    y29 = random.randint(0, 3)
    c1.execute("Update l11 set P2='{}' where day='friday'".format(m[y29]))
    y30 = random.randint(0, 3)
    c1.execute("Update l11 set P3='{}' where day='friday'".format(m[y30]))
    y31 = random.randint(0, 3)
    c1.execute("Update l11 set P4='{}' where day='friday'".format(m[y31]))
    y32 = random.randint(0, 3)
    c1.execute("Update l11 set P5='{}' where day='friday'".format(m[y32]))
    y33 = random.randint(0, 3)
    c1.execute("Update l11 set P6='{}' where day='friday'".format(m[y33]))
    y34= random.randint(0, 3)
    c1.execute("Update l11 set P7='{}' where day='friday'".format(m[y34]))
    y35 = random.randint(0, 3)
    c1.execute("Update l11 set P8='{}' where day='friday'".format(m[y35]))
  
    d1.commit()
    print("Generated")
    print("-----")
  elif cle == 12 :
    d1 = msc.connect(host="localhost", user="root",
                     password="root", database="Time_table_arrangement")
    c1 = d1.cursor()
    m = [ "Math/cs", "Chem", "Eng","Bio/cs"]
    c1.execute("Update l12 set P1='{}' ".format("Phy"))
    y1 = random.randint(0, 3)
    c1.execute("Update l12 set P2='{}' where day='monday'".format(m[y1]))
    y2 = random.randint(0, 3)
    c1.execute("Update l12 set P3='{}' where day='monday'".format(m[y2]))
    y3 = random.randint(0, 3)
    c1.execute("Update l12 set P4='{}' where day='monday'".format(m[y3]))
    y4 = random.randint(0, 3)
    c1 .execute("Update l12 set P5='{}' where day='monday'".format(m[y4]))
    y5 = random.randint(0, 3)
    c1.execute("Update l12 set P6='{}' where day='monday'".format(m[y5]))
    y6 = random.randint(0, 3)
    c1.execute("Update l12 set P7='{}' where day='monday'".format(m[y6]))
    y7 = random.randint(0, 3)
    c1.execute("Update l12 set P8='{}' where day='monday'".format(m[y7]))
   
    y8 = random.randint(0, 3)
    c1.execute("Update l12 set P2='{}' where day='tuesday'".format(m[y8]))
    y9 = random.randint(0, 3)
    c1.execute("Update l12 set P3='{}' where day='tuesday'".format(m[y9]))
    y10 = random.randint(0, 3)
    c1.execute("Update l12 set P4='{}' where day='tuesday'".format(m[y10]))
    y11 = random.randint(0, 3)
    c1.execute("Update l12 set P5='{}' where day='tuesday'".format(m[y11]))
    y12 = random.randint(0, 3)
    c1.execute("Update l12 set P6='{}' where day='tuesday'".format(m[y12]))
    y13 = random.randint(0, 3)
    c1.execute("Update l12 set P7='{}' where day='tuesday'".format(m[y13]))
    y14 = random.randint(0, 3)
    c1.execute("Update l12 set P8='{}' where day='tuesday'".format(m[y14]))
   
    y15 = random.randint(0, 3)
    c1.execute("Update l12 set P2='{}' where day='wednesday'".format(m[y15]))
    y16 = random.randint(0, 3)
    c1.execute("Update l12 set P3='{}' where day='wednesday'".format(m[y16]))
    y17 = random.randint(0, 3)
    c1.execute("Update l12 set P4='{}' where day='wednesday'".format(m[y17]))
    y18 = random.randint(0, 3)
    c1.execute("Update l12 set P5='{}' where day='wednesday'".format(m[y18]))
    y19 = random.randint(0, 3)
    c1.execute("Update l12 set P6='{}' where day='wednesday'".format(m[y19]))
    y20 = random.randint(0, 3)
    c1.execute("Update l12 set P7='{}' where day='wednesday'".format(m[y20]))
    y21 = random.randint(0, 3)
    c1.execute("Update l12 set P8='{}' where day='wednesday'".format(m[y21]))
    
    y22 = random.randint(0, 3)
    c1.execute("Update l12 set P2='{}' where day='thursday'".format(m[y22]))
    y23 = random.randint(0, 3)
    c1.execute("Update l12 set P3='{}' where day='thursday'".format(m[y23]))
    y24 = random.randint(0, 3)
    c1.execute("Update l12 set P4='{}' where day='thursday'".format(m[y24]))
    y25 = random.randint(0, 3)
    c1.execute("Update l12 set P5='{}' where day='thursday'".format(m[y25]))
    y26 = random.randint(0, 3)
    c1.execute("Update l12 set P6='{}' where day='thursday'".format(m[y26]))
    y27 = random.randint(0, 3)
    c1.execute("Update l12 set P7='{}' where day='thursday'".format(m[y27]))
    y28 = random.randint(0, 3)
    c1.execute("Update l12 set P8='{}' where day='thursday'".format(m[y28]))
    
    y29 = random.randint(0, 3)
    c1.execute("Update l12 set P2='{}' where day='friday'".format(m[y29]))
    y30 = random.randint(0, 3)
    c1.execute("Update l12 set P3='{}' where day='friday'".format(m[y30]))
    y31 = random.randint(0, 3)
    c1.execute("Update l12 set P4='{}' where day='friday'".format(m[y31]))
    y32 = random.randint(0, 3)
    c1.execute("Update l12 set P5='{}' where day='friday'".format(m[y32]))
    y33 = random.randint(0, 3)
    c1.execute("Update l12 set P6='{}' where day='friday'".format(m[y33]))
    y34 = random.randint(0, 3)
    c1.execute("Update l12 set P7='{}' where day='friday'".format(m[y34]))
    y35 = random.randint(0, 3)
    c1.execute("Update l12 set P8='{}' where day='friday'".format(m[y35]))
   
    d1.commit()
    print("Generated")
    print("----------")
  else:
    print("Entered class doesn't exist in our database")


def create_user():
    name=input("Tell me a user name:")
    password=input("Tell me a password:")
    """Function to create a new user with a plain text password."""
    d = msc.connect(host="localhost", user="root", password="root", database="Time_table_arrangement")
    c = d.cursor()
    try:
        c.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (name, password))
        d.commit()
        print("User  created successfully.")
    except msc.Error as err:
        print(f"Error: {err}")
    finally:
        c.close()
        d.close()


def authenticate():
    """Function to authenticate the user."""
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    
    d = msc.connect(host="localhost", user="root", password="root", database="Time_table_arrangement")
    c = d.cursor()
    c.execute("SELECT password FROM users WHERE username = %s", (username,))
    result = c.fetchone()
    
    if result:
        stored_password = result[0]
        if password == stored_password:
            print("Authentication successful.")
            while True:
                print("----Welcome----")
                print("Enter 1 for Teacher")
                print("Enter 2 for Student")
                print("Enter 3 to Exit")
  
                a = int(input("Enter who you are:- "))
                if a == 1:
                    Teacher()
                elif a == 2:
                    student()
                elif a == 3:
                    print("----Thank you----")
                break
        else:
            print("Authentication failed. Incorrect password.")
            return False
    else:
        print("Authentication failed. User not found.")
        return None
  
    c.close()
    d.close()


def Teacher():
  print("----Teacher Menu----")
  print("1.Add Teacher")
  print("2.Delete Teacher")
  print("3.Add class")
  print("4.Delete class")
  print("5.Generate timetable")
  print("Enter any number to go back")
  print("-----------------")
  b = int(input("Enter what you want to do:- "))


  if b == 1:
    AddTeacher()
  elif b == 2:
    DelTeacher()
  elif b == 3:
    AddClass()
  elif b == 4:
    DelClass()
  elif b == 5:
    GenTT()
  else:
    print("Enter a valid number")
    print("--------------------")
def student():
  print("----Student Menu----")
  print("1.Select class to view timetable")
  print("2.View subjectwise timetable")
  print("Enter any number to go back")


  f = int(input("Enter what you want to do:- "))
  if f == 1:
    ViewTT()
  elif f == 2:
    Sub()
  else:
    print("Enter a valid no.")
    print("-----------------")
def ViewTT():
  try:
    ec = input("Enter your class:- ")
    d3 = msc.connect(host="localhost", user="root",
                       password="root", database="Time_table_arrangement")
    c3 = d3.cursor()
    c3.execute("select * from {}".format(ec))
    tt = c3.fetchall()
    print("DAY/Period", "-"*5, "P1", "-"*5, "P2", "-"*5, "P3", "-" *5, "P4", "-"*5, "P5", "-"*5, "P6", "-"*5, "P7", "-"*5, "P8")
    for i in tt:
      l10 = len(i[0])
      l11 = len(i[1])
      l12 = len(i[2])
      l13 = len(i[3])
      l14 = len(i[4])
      l15 = len(i[5])
      l16 = len(i[6])
      l17 = len(i[7])
      l18 = len(i[8])
      print(i[0], "-"*(15-l10), i[1], "-"*(15-l11), i[2], "-"*(15-l12), i[3], "-"*(15-l13),
              i[4], "-"*(15-l14), i[5], "-"*(15-l15), i[6], "-"*(15-l16), i[7], "-"*(15-l17), i[8])
      d3.commit()
  except:
    print("Either entered class/section doesn't exist or")
    print("Recheck and enter appropriate values")


  print("-----------------")
def Sub():
  try:
    ecd = input("Enter your class:- ")
    
    subd = input("Enter subject:- ")
    d8 = msc.connect(host="localhost", user="root",password="root", database="Time_table_arrangement")
    c8 = d8.cursor()
    c8.execute("select day from {} where P1 like '%{}%' ;".format(ecd, subd))
    pr1 = c8.fetchall()
    pl1 = len(pr1)
    for i in range(1):
      for j in pr1:
        print("P1", j[0])
    c8.execute("select day from {} where P2 like '%{}%' ;".format(ecd, subd))
    pr2 = c8.fetchall()
    pl2 = len(pr2)
    for i in range(1):
      for j in pr2:
        print("P2", j[0])
    c8.execute("select day from {} where P3 like '%{}%' ;".format(ecd, subd))
    pr3 = c8.fetchall()
    pl3 = len(pr3)
    for i in range(1):
      for j in pr3:
        print("P3", j[0])
    c8.execute("select day from {} where P4 like '%{}%' ;".format(ecd, subd))
    pr4 = c8.fetchall()
    pl4 = len(pr4)
    for i in range(1):
      for j in pr4:
        print(" P4", j[0])
    c8.execute("select day from {} where P5 like '%{}%' ;".format(ecd, subd))
    pr5 = c8.fetchall()
    pl5 = len(pr5)
    for i in range(1):
      for j in pr5:
        print("P5", j[0])
    c8.execute("select day from {} where P6 like '%{}%' ;".format(ecd, subd))
    pr6 = c8.fetchall()
    pl6 = len(pr6)
    for i in range(1):
      for j in pr6:
        print("P6", j[0])
    c8.execute("select day from {} where P7 like '%{}%' ;".format(ecd, subd))
    pr7 = c8.fetchall()
    pl7 = len(pr7)
    for i in range(1):
      for j in pr7:
        print("P7", j[0])
    c8.execute("select day from {} where P8 like '%{}%' ;".format(ecd, subd))
    pr8 = c8.fetchall()
    pl8 = len(pr8)
    for i in range(1):
      for j in pr8:
        print("P8", j[0])
  except:
    print("Enter appropriate values")
while True:
  print("Hi there!!! Good to see u ")
  print("1.Create a user")
  print("2.Dive right into our mission")
  D= int(input("What are we going to do today???"))
  if D==1:
    create_user()
  elif D==2:
    authenticate()
  else:
    print("See you later!!")


