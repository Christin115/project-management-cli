from .project import Project
class User:
    def __init__(self,name,projects=None):
        self.name=name
        self.projects=projects or []
    def add_project(self,title):
        self.projects.append(Project(title))
    def to_dict(self):
        return {"name":self.name,"projects":[p.to_dict() for p in self.projects]}
    @classmethod
    def from_dict(cls,d):
        return cls(d["name"],[Project.from_dict(x) for x in d.get("projects",[])])
