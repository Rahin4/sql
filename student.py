import mysql.connector
from dotenv import load_dotenv
import os 
import re
from datetime import datetime
load_dotenv()

def db_connect():
    connection=mysql.connector.connect(
    host=os.getenv("host"),
    user=os.getenv("user"),
    password=os.getenv("password"),
    db=os.getenv("database"))
    print("database connected....")
    return connection

def get_int_id(hello):
    while True:
        try:
            prompt=hello
            stu_id=int(input(f"{prompt} "))
            if stu_id<=0:
             print(f"{prompt} must be positive")
             continue
            return stu_id
        except ValueError:
              print("please enter numbers only")

def get_string(str):
    while True:
        try:
            name=input(f"{str}").strip()

            if not name:
                print(f"{str} cannot be empty ")
                continue
            if not name.replace(" ","").isalpha():
                print(f"{str} must contain letters only ")
                continue
        except :
            print("not valid , try again")
        return name

def check_mail():
    while True:
        semail= input("enter your valid email address  ")
        if not semail :
            print("email block cannot be empty \n")
        pattern= r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern,semail):
            print("invalid email , please check ")
            continue
        return semail


def datechecker():
    dob=input("enter date of birth (YYYY-MM-DD): ")
    while True:
     try:
         dob_date=datetime.strptime(dob,"%Y-%m-%d").date()

         if dob_date>datetime.today().date():
            print("DOB cannot be in future")
            continue
         return dob_date
     except ValueError:
         print("INVALID DATE FORMAT USE (YYYY-MM-DD) FORMAT ")




def student_info(s_id,studentname, semail,dob):
    sql="insert into student_info(student_id,name,email,dob) values(%s,%s,%s,%s)"
    cursor.execute(sql,(s_id,studentname,semail,dob))
    conn.commit()
    print(f"student {studentname} is added in the database")

def course(c_id,name,credit):
    sql2="insert into course(course_id, course_name,credit) values (%s ,%s,%s)"
    cursor.execute(sql2,(c_id,name,credit))
    conn.commit()

def enrollmets(s_id,c_id,grade=None):
    sql3="insert into enrollmets(student_id,course_id,grade) values (%s,%s,%s)"
    cursor.execute(sql3,(s_id,c_id,grade))
    conn.commit()


def update(identifier, by="id",name=None, email=None, dob=None):
    updates=[]
    params=[]
    if name :
        updates.append("name=%s")
        params.append(name)
    if email:
        updates.append("email=%s")
        params.append(email)
    if dob:
        updates.append("dob=%s")
        params.append(dob)
    
    if not updates:
        print("nothing to update ")
        return
    
    if by =="id":
        where_clause="student_id=%s"
    elif by=="email":
        where_clause="email=%s"
    elif by=="name":
        where_clause ="name=%s"
    else:
        raise ValueError("invalid identifier type")
    

    params.append(identifier)

    sql4=f"""update student_info 
    set {', '.join(updates)}
    where {where_clause}
    """
    cursor.execute(sql4,params)
    conn.commit()
    print("✅ Student updated successfully.")



def delete(id=None,name=None):
    if name:
        sqlww= "Delete from student_info where name=%s"
        cursor.execute(sqlww,(name,))
        conn.commit()
        print(f"{name} is deletd successfully")
    if id:
        sqlop="Delete from student_info where student_id=%s"
        cursor.execute(sqlop,(id,))
        conn.commit()
        print(f"{id} is deleted successfully ")



maininput=input("press 1 to input \npress 2 to update \npress 3 to delete:: ")

if maininput=="1":
    conn=db_connect()
    cursor=conn.cursor()
    stu_id=get_int_id("registration number: ")
    cou_id=get_int_id("course_code:: ")
    studentame=get_string("student name ")
    semail=check_mail()
    dob=datechecker()
    coursename=get_string("course name ")
    credit=get_int_id("credit number:: ")
    grade=get_int_id("grade :: ")
    course(cou_id,coursename,credit)
    student_info(stu_id,studentame,semail,dob)
    enrollmets(stu_id,cou_id,grade)

if maininput=="2":
   conn=db_connect()
   cursor=conn.cursor()
   iden= input("identifier by name,id or email : ")
   bywhat=input("by what name , id or email :  ")
   updateo= input("what you want to update , add new email, or id : ")
   update(iden,by=bywhat,email=updateo) 
   conn.commit()


if maininput=="3":
    conn=db_connect()
    cursor=conn.cursor()
    delo= input("delete by name ")
    delete(name=delo)
    conn.commit()



cursor.close()
conn.close()