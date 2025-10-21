from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status

from repositories import TaskRepository
from schemas import STaskAdd, STask, STaskId, STaskUpdate

router = APIRouter(
    prefix="/tasks",
    tags=["ЗАДАНИЯ"],
)

@router.post("", response_model=STaskId)
def add_task(task: Annotated[STaskAdd, Depends()]) -> STaskId:
    task_id = TaskRepository.add_one(task)
    return {"ok": True, "task_id": task_id}

@router.get("", response_model=list[STask])
def get_tasks() -> list[STask]:
    tasks = TaskRepository.find_all()
    return tasks

@router.get("/{task_id}", response_model=STask)
def get_task(task_id: int) -> STask:
    task = TaskRepository.find_by_id(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task

@router.put("/{task_id}", response_model=STask)
def update_task(task_id: int, task_data: STaskUpdate) -> STask:
    updated_task = TaskRepository.update_one(task_id, task_data)
    if updated_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return updated_task

@router.delete("/{task_id}")
def delete_task(task_id: int):
    success = TaskRepository.delete_one(task_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return {"ok": True, "message": "Task deleted successfully"}