from database.database import conn,cursor

def get_student_marks(student_name):
    sql="select * from student_details where student_name=%s "
    val=(student_name,)

    cursor.execute(sql,val)
    user_details=cursor.fetchone()
    return user_details