from fastapi import APIRouter, Depends,status
from src.utils.db import get_db
from src.tasks import controller
from src.tasks.dtos import TaskSchema , TaskResponseSchema
from sqlalchemy.orm import Session
from src.utils.helpers import  is_authenticated
from src.user.models import UserModel

task_router = APIRouter(prefix="/tasks")

@task_router.post("/create",response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create_task(body:TaskSchema, db: Session = Depends(get_db), user:UserModel = Depends(is_authenticated)):
      return controller.create_task(body,db,user)

@task_router.get("/all_tasks", response_model=list[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_all_tasks(db: Session = Depends(get_db),user:UserModel = Depends(is_authenticated)):
    return controller.get_tasks(db,user)

@task_router.get("/one_task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def get_one_task(task_id:int, db: Session = Depends(get_db),user:UserModel = Depends(is_authenticated)):
    return controller.get_one_task(task_id, db)

@task_router.put("/update_task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED     )
def update_task(task_id:int, body:TaskSchema, db: Session = Depends(get_db),user:UserModel = Depends(is_authenticated)):
    return controller.update_task(task_id, body, db,user)

@task_router.delete("/delete_task/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int, db: Session = Depends(get_db),user:UserModel = Depends(is_authenticated)):
    return controller.delete_task(task_id, db, user)