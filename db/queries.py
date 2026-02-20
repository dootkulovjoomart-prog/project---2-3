creat_task ="""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT ,
        task_text TEXT 

    
    )
"""


# CRUID - CREATE ,READ,UPDATE,DELETE

insert_task = "INSERT INTO tasks (task_text , updated_at) VALUES (?,?)"
select_task = "SELECT id , task_text , completed , updated_at FROM tasks"

select_task_completed = "SELECT id , task_text , completed , updated_at  FROM tasks WHERE completed = 1"
select_task_uncompleted = "SELECT id , task_text , completed , updated_at FROM tasks WHERE completed = 0"

update_task = "UPDATE tasks SET task_text = ? ,  updated_at=? WHERE id = ?"
delete_task = "DELETE FROM tasks WHERE id = ? "
delete_task_completed =  "DELETE FROM tasks, completed WHERE id = ? "
