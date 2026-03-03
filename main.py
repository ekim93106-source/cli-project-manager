import argparse
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data




def add_user(args):
    data = load_data()
    User.set_id_counter(data["users"])

    new_user = User(args.name, args.email)
    data["users"].append(new_user.to_dict())

    save_data(data)
    print("User added successfully!")


def list_users(args):
    data = load_data()

    if not data["users"]:
        print("No users found.")
        return

    for user in data["users"]:
        print(user)




def add_project(args):
    data = load_data()
    Project.set_id_counter(data["projects"])

    # Check if user exists
    user = next(
        (u for u in data["users"] if u["id"] == args.user_id),
        None
    )

    if not user:
        print("User not found.")
        return

    new_project = Project(
        args.title,
        args.description,
        args.due
    )

    data["projects"].append(new_project.to_dict(args.user_id))

    save_data(data)
    print("Project added successfully!")


def list_projects(args):
    data = load_data()

    if not data["projects"]:
        print("No projects found.")
        return

    for project in data["projects"]:
        print(project)




def add_task(args):
    data = load_data()
    Task.set_id_counter(data["tasks"])

    # Check if project exists
    project = next(
        (p for p in data["projects"] if p["id"] == args.project_id),
        None
    )

    if not project:
        print("Project not found.")
        return

    new_task = Task(args.title, args.project_id)

    data["tasks"].append(new_task.to_dict())

    save_data(data)
    print("Task added successfully!")


def list_tasks(args):
    data = load_data()

    if not data["tasks"]:
        print("No tasks found.")
        return

    for task in data["tasks"]:
        print(task)


def complete_task(args):
    data = load_data()

    for task in data["tasks"]:
        if task["id"] == args.task_id:
            task["status"] = "completed"
            save_data(data)
            print("Task marked as completed!")
            return

    print("Task not found.")




def main():
    parser = argparse.ArgumentParser(description="CLI Project Manager")
    subparsers = parser.add_subparsers()

    
    add_user_parser = subparsers.add_parser("add-user")
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    
    list_users_parser = subparsers.add_parser("list-users")
    list_users_parser.set_defaults(func=list_users)

    
    add_project_parser = subparsers.add_parser("add-project")
    add_project_parser.add_argument("--user-id", type=int, required=True)
    add_project_parser.add_argument("--title", required=True)
    add_project_parser.add_argument("--description", required=True)
    add_project_parser.add_argument("--due", required=True)
    add_project_parser.set_defaults(func=add_project)

    
    list_projects_parser = subparsers.add_parser("list-projects")
    list_projects_parser.set_defaults(func=list_projects)

    # Add Task
    add_task_parser = subparsers.add_parser("add-task")
    add_task_parser.add_argument("--project-id", type=int, required=True)
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.set_defaults(func=add_task)

    
    list_tasks_parser = subparsers.add_parser("list-tasks")
    list_tasks_parser.set_defaults(func=list_tasks)

    complete_task_parser = subparsers.add_parser("complete-task")
    complete_task_parser.add_argument("--task-id", type=int, required=True)
    complete_task_parser.set_defaults(func=complete_task)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()