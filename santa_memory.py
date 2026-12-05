from pathlib import Path
import json

class Santa_memory:
    def __init__(self):
        self.projects = []
        print("Santa_memory init")
        file = Path("./data.txt")
        if file.is_file():
            with open("./data.txt", mode="r", encoding="utf-8") as f:
                text = f.read()
                self.projects = json.loads(text)
                print("data file loaded")
    def save(self):
        with open("./data.txt", mode="w", encoding="utf-8") as f:
            text = json.dumps(self.projects)
            f.write(text)
    def create_project(self, name, owner):
        for p in self.projects:
            if name == p["name"]:
                return False
        self.projects.append({"name": name, "owner": owner, "members": [owner], "table": []})
        self.save()
    def get_posible_projects(self, id):
        possible = []
        for p in self.projects:
            triger = True
            for m in p["members"]:
                if m['id'] == id:
                    triger = False
                    break
            if triger:
                possible.append(p["name"])
        return possible
    def add_member(self, p_name, id, name):
        project = {}
        for p in self.projects:
            if p["name"] == p_name:
                project = p
                break
        project["members"].append({"id": id, "name": name})
        self.save()
    def get_owners_projects(self, id):
        projects = []
        for p in self.projects:
            if p["owner"]["id"] == id:
                projects.append(p["name"])
        return projects
    def delete_project(self, name):
        for index, p in enumerate(self.projects):
            if p["name"] == name:
                del self.projects[index]
                break
        self.save()
    def get_projects_by_user_id(self, id):
        projects = []
        for p in self.projects:
            for m in p["members"]:
                if m["id"] == id:
                    projects.append(p["name"])
        return projects
    def delete_member(self, id, p_name):
        for p in self.projects:
            if p["name"] == p_name:
                for index, member in enumerate(p["members"]):
                    if member["id"] == id:
                        del p["members"][index]
                        self.save()
                        return