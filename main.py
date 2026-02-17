from db import main_db
import flet as ft


def main(page : ft.Page):
    page.title = 'Todo list '
    page.theme_mode = ft.ThemeMode.LIGHT

    task_list = ft.Column()

    def viev_task(task_id , task_text):
        task_field = ft.TextField(value=task_text , read_only=True, expand=True)

        def eneble_edit(_):
            if task_field.read_only == True:
                task_field.read_only = False
            else:
                task_field.read_only = True

        def delete_task_db(_):
            main_db.delete_task(task_id=task_id)
            task_list.controls.remove(task_row)
            

        edit_button =ft.IconButton(icon = ft.Icons.EDIT , on_click=eneble_edit)
        delete_button =ft.IconButton(icon =ft.Icons.DELETE , icon_color=ft.Colors.RED , on_click=delete_task_db)
        task_row =ft.Row([task_field , edit_button , delete_button])
        return task_row
    


    def add_task_db(_):
        if text_input.value:
            task = text_input.value
            task_id = main_db.add_task(task=task)
            print(f"Задача {task} успешно записали! ID - {task_id}")
            task_list.controls.append(viev_task(task_id = task_id , task_text= task))
            
    text_input = ft.TextField(label ='Enter text ', expand=True , on_submit= add_task_db)
    send_button = ft.IconButton(icon=ft.Icons.SEND , on_click=add_task_db)

    main_object = ft.Row([text_input, send_button])



    page.add(main_object , task_list)
if __name__== "__main__":
    main_db.init_db()
    ft.run(main)
