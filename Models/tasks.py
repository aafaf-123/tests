from peewee import *
from Models.Base import Base


class Task(Base):
    id = PrimaryKeyField()
    task = TextField()
    completed = BooleanField(default=False)

    class Meta:
        table_name = 'tasks'
        table_settings = ['DEFAULT CHARSET=utf8mb4']  # Добавь эту строку