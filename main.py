import argparse
from utils.storage import load,save
users=load()
p=argparse.ArgumentParser()
sp=p.add_subparsers(dest="cmd")
a=sp.add_parser("add-user");a.add_argument("--name",required=True)
l=sp.add_parser("list-users")
ap=sp.add_parser("add-project");ap.add_argument("--user",required=True);ap.add_argument("--title",required=True)
lp=sp.add_parser("list-projects");lp.add_argument("--user",required=True)
at=sp.add_parser("add-task");at.add_argument("--project",required=True);at.add_argument("--title",required=True)
lt=sp.add_parser("list-tasks");lt.add_argument("--project",required=True)
ct=sp.add_parser("complete-task");ct.add_argument("--project",required=True);ct.add_argument("--title",required=True)
args=p.parse_args()
if args.cmd=="add-user":
    from models.user import User
    users.append(User(args.name)); save(users); print("User added")
elif args.cmd=="list-users":
    [print(u.name) for u in users]
elif args.cmd=="add-project":
    [u.add_project(args.title) or save(users) or print("Project added") for u in users if u.name==args.user]
elif args.cmd=="list-projects":
    [print(pr.title) for u in users if u.name==args.user for pr in u.projects]
elif args.cmd=="add-task":
    for u in users:
        for pr in u.projects:
            if pr.title==args.project:
                pr.add_task(args.title); save(users); print("Task added")
elif args.cmd=="list-tasks":
    for u in users:
        for pr in u.projects:
            if pr.title==args.project:
                [print(f"{t.title} - {'Done' if t.completed else 'Pending'}") for t in pr.tasks]
elif args.cmd=="complete-task":
    for u in users:
        for pr in u.projects:
            if pr.title==args.project and pr.complete_task(args.title):
                save(users); print("Task completed")
else:
    p.print_help()
