from sqlalchemy import select, update, delete

from database import new_session, TaskOrm
from schemas import STaskAdd, STask, STaskUpdate


class TaskRepository:
    @classmethod
    def add_one(cls, data: STaskAdd) -> int:
        with new_session() as session:
            task_dict = data.model_dump()
            task = TaskOrm(**task_dict)
            session.add(task)
            session.commit()
            return task.id

    @classmethod
    def find_all(cls) -> list[STask]:
        with new_session() as session:
            query = select(TaskOrm)
            result = session.execute(query)
            task_models = result.scalars().all()
            return [STask.model_validate(task_model) for task_model in task_models]

    @classmethod
    def find_by_id(cls, task_id: int) -> STask | None:
        with new_session() as session:
            query = select(TaskOrm).where(TaskOrm.id == task_id)
            result = session.execute(query)
            task_model = result.scalar_one_or_none()

            if task_model is None:
                return None
            return STask.model_validate(task_model)

    @classmethod
    def update_one(cls, task_id: int, data: STaskUpdate) -> STask | None:
        with new_session() as session:
            query = select(TaskOrm).where(TaskOrm.id == task_id)
            result = session.execute(query)
            task_model = result.scalar_one_or_none()

            if task_model is None:
                return None

            update_data = data.model_dump(exclude_unset=True)
            if not update_data:
                return STask.model_validate(task_model)

            for field, value in update_data.items():
                setattr(task_model, field, value)

            session.commit()
            return STask.model_validate(task_model)

    @classmethod
    def delete_one(cls, task_id: int) -> bool:
        with new_session() as session:
            query = select(TaskOrm).where(TaskOrm.id == task_id)
            result = session.execute(query)
            task_model = result.scalar_one_or_none()

            if task_model is None:
                return False

            session.delete(task_model)
            session.commit()
            return True