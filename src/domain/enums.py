from enum import StrEnum

class StatusEnum(StrEnum):
    TODO = 'todo'
    INPROGRESS = 'in_progress'
    DONE = 'done'

class PriorityEnum(StrEnum):
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'