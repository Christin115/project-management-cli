from .task import Task
class Project:
    def __init__(self,title,contributors=None,tasks=None):
        self.title=title
        self.contributors=contributors or []
        self.tasks=tasks or []
    def add_task(self,title):
        self.tasks.append(Task(title))
    def complete_task(self,title):
        for t in self.tasks:
            if t.title==title:
                t.complete(); return True
        return False
    def to_dict(self):
        return {"title":self.title,"contributors":self.contributors,"tasks":[t.to_dict() for t in self.tasks]}
    @classmethod
    def from_dict(cls,d):
        return cls(d["title"],d.get("contributors",[]),[Task.from_dict(x) for x in d.get("tasks",[])])
