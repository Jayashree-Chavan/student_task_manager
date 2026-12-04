import mysql.connector

def get_database_connection():

    connection=mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "9jMp6Pvgvi92bHo.root",
        password = "gTnTyPjaGg25zMqy",
        database = "student_task_manager",
        port = "4000"
    )

    return connection