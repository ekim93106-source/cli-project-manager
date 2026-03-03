class Project:
    _id_counter = 1  

    def __init__(self, title, description, due_date, user=None):
        self._id = Project._id_counter
        Project._id_counter += 1

        self._title = title
        self._description = description
        self._due_date = due_date
        self._user = user

    

    @property
    def id(self):
        return self._id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value:
            raise ValueError("Project title cannot be empty")
        self._title = value

    @property
    def description(self):
        return self._description

    @property
    def due_date(self):
        return self._due_date

    

    def to_dict(self, user_id):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "user_id": user_id
        }

    @classmethod
    def set_id_counter(cls, projects):
        valid_projects = [
            p for p in projects
            if isinstance(p, dict) and "id" in p
        ]

        if valid_projects:
            cls._id_counter = max(p["id"] for p in valid_projects) + 1

    def __str__(self):
        return f"Project(id={self.id}, title='{self.title}', due_date='{self.due_date}')"