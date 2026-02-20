from db import main_db
import flet as ft
import datetime as dt

def main(page : ft.Page):
    page.title = 'Todo list '
    page.theme_mode = ft.ThemeMode.LIGHT

    task_list = ft.Column()
    filter_type = 'all'

    def load_tasks():
        task_list.controls.clear()
        for task_id , task_text, completed , updated_at in main_db.get_task(filter_type):
             task_list.controls.append(viev_task(task_id = task_id , task_text= task_text , completed = completed , updated_at=updated_at))


    def viev_task(task_id , task_text , completed = None , updated_at = None):
        task_field = ft.TextField(value=task_text , read_only=True, expand=True)


        checkbox_task = ft.Checkbox(value=bool(completed), on_change=lambda e: toggle_task(task_id=task_id, is_completed=e.control.value))

        def eneble_edit(_):
            if task_field.read_only == True:
                task_field.read_only = False
            else:
                task_field.read_only = True

        def delete_task_db(_):
            main_db.delete_task(task_id=task_id)
            task_list.controls.remove(task_row)

        def save_task(_):
            main_db.update_task(task_id=task_id, new_task_text=task_field.value ,updated_at=updated_at)
            task_field.read_only = True

        



        save_button = ft.IconButton(icon=ft.Icons.SAVE,icon_color=ft.Colors.BLUE ,on_click=save_task)
        edit_button =ft.IconButton(icon = ft.Icons.EDIT ,icon_color=ft.Colors.BLACK ,on_click=eneble_edit)
        delete_button =ft.IconButton(icon =ft.Icons.DELETE , icon_color=ft.Colors.RED , on_click=delete_task_db)
        task_row =ft.Row([checkbox_task , task_field , edit_button , delete_button,save_button ])
        return task_row
    
    def toggle_task(task_id , is_completed):
        print(is_completed)
        main_db.update_task(task_id=task_id , completed = int(is_completed))
        print(int(is_completed))
        load_tasks()
        

    
    def add_task_db(_):
        if len(text_input.value) < 101:
            task = text_input.value
            updated_at= dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            task_id = main_db.add_task(task=task , updated_at=updated_at )
            print(f"Задача {task} успешно записали! ID - {task_id} - {updated_at}")
            task_list.controls.append(viev_task(task_id = task_id , task_text= task , updated_at= updated_at))
            
    text_input = ft.TextField(label ='Enter text ', expand=True , on_submit= add_task_db)
    send_button = ft.IconButton(icon=ft.Icons.SEND , icon_color=ft.Colors.GREEN , on_click=add_task_db)

    main_object = ft.Row([text_input, send_button])

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_tasks()


    def delet_completed(_):
            main_db.delet_completed_task()
            load_tasks()

    filter_buttons = ft.Row([
        ft.ElevatedButton('Все задачи ' ,on_click=lambda e : set_filter ('all')),
        ft.ElevatedButton('Не готовые задачи ',on_click=lambda e : set_filter ('uncompleted')),
        ft.ElevatedButton(' Готовые задачи ',on_click=lambda e : set_filter ('completed')),
        ft.ElevatedButton('Удалить готовые задачи',on_click=delet_completed)

    ], alignment= ft.MainAxisAlignment.SPACE_EVENLY)



    page.add(main_object , filter_buttons , task_list)
    load_tasks()

if __name__== "__main__":
    main_db.init_db()
    ft.run(main)
