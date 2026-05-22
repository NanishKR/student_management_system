from database.database import conn,cursor

def get_Admin_details(admin_name):
    sql = "select * from admin_details where admin_name=%s"
    val = (admin_name,)

    cursor.execute(sql, val)
    admin_details=cursor.fetchone()

    return admin_details

def add_student_details(student_name,sub1,sub2,sub3):
    sql="insert into student_details(student_name,sub1,sub2,sub3) values(%s,%s,%s,%s)"
    val=(student_name,sub1,sub2,sub3)

    user=cursor.execute(sql,val)
    conn.commit()

    return user