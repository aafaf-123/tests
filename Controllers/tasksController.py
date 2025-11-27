from Models.tasks import Task
from Connection.Connection import connect


class tasksController:
    @classmethod
    def add(cls, task_text):
        # Создаем таблицу перед использованием
        db = connect()
        db.create_tables([Task])

        Task.create(task=task_text, completed=True)

    @classmethod
    def get(cls, task_text):
        return Task.get_or_none(Task.task == task_text)

    @classmethod
    def delete(cls, task_text):
        task = Task.get_or_none(Task.task == task_text)
        if task:
            task.delete_instance()


if __name__ == '__main__':
    tasksController.add('Сделать уроки')