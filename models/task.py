class Task:
    _id_counter = 1  

    def __init__(self, title, project_id, status="pending"):
        self._id = Task._id_counter
        Task._id_counter += 1

        self._title = title
        self._project_id = project_id
        self._status = status

    

    @property
    def id(self):
        return self._id

    @property
    def title(self):
        return self._title

    @property
    def project_id(self):
        return self._project_id

    @property
    def status(self):
        return self._status

    

    def complete(self):
        self._status = "completed"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "status": self.status
        }

    @classmethod
    def set_id_counter(cls, tasks):
        valid_tasks = [
            t for t in tasks
            if isinstance(t, dict) and "id" in t
        ]

        if valid_tasks:
            cls._id_counter = max(t["id"] for t in valid_tasks) + 1

    def __str__(self):
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"