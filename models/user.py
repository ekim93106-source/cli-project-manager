class User:
    _id_counter = 1  

    def __init__(self, name, email):
        self._id = User._id_counter
        User._id_counter += 1

        self._name = name
        self._email = email
        self.projects = []  

    

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        self._name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email address")
        self._email = value

    

    def add_project(self, project):
        self.projects.append(project)

    def to_dict(self):
        """Convert User object to dictionary for JSON storage"""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def set_id_counter(cls, users):
        """Safely update ID counter based on stored users"""
        
        valid_users = [
            u for u in users
            if isinstance(u, dict) and "id" in u
        ]

        if valid_users:
            cls._id_counter = max(u["id"] for u in valid_users) + 1

    def __str__(self):
        return f"User(id={self.id}, name='{self.name}', email='{self.email}')"