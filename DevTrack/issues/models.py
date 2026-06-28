from datetime import datetime
from abc import ABC, abstractmethod

class BaseEntity(ABC):
    @abstractmethod
    def validate(self):
        pass

    def to_dict(self):
        return dict(self.__dict__)

class Reporter(BaseEntity):
    def __init__(self, id, name, email, team):
        self.id = id
        self.name = name
        self.email = email
        self.team = team

    def validate(self):
        if not self.id:
            raise ValueError("ID cannot be empty")
        elif type(self.id) is not int:
            raise ValueError("ID must be a number")
        elif self.id <= 0:
            raise ValueError("ID must be a positive integer")
        if not self.name:
            raise ValueError("Name cannot be empty")
        if not self.email:
            raise ValueError("Email cannot be empty")
        elif '@' not in self.email:
            raise ValueError("Invalid email format")
        

class Issue(BaseEntity):
    def __init__(self, id, title, description, status, priority, reporter_id):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.reporter_id = reporter_id
        self.created_at = datetime.now()
    
    def validate(self):
        if not self.id:
            raise ValueError("ID cannot be empty")
        elif type(self.id) is not int:
            raise ValueError("ID must be a number")
        elif self.id <= 0:
            raise ValueError("ID must be a positive integer")
        if not self.title:
            raise ValueError("Title cannot be empty")
        if self.status not in ['open', 'in_progress', 'closed', 'resolved']:
            raise ValueError("Invalid status")
        if self.priority not in ['low', 'medium', 'high', 'critical']:
            raise ValueError("Invalid priority")
        if not self.reporter_id:
            raise ValueError("Reporter Id cannot be null")

class CriticalIssue(Issue):
    def describe(self):
        return f"[URGENT] {self.title} — needs immediate attention"

class LowPriorityIssue(Issue):
    def describe(self):
        return f"{self.title} — low priority, handle when free"
