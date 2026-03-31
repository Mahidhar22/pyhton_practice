#Task:store application log message in a file
def write_log(message):
    with open(r"C:\Users\lokesh\Desktop\Mahidhar_py_pract\chapter-9\app.log","a") as file:
        file.write(message+"\n")

write_log("APP Started") 
write_log("APP Running") 