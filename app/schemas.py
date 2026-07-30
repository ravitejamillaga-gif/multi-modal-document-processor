from pydantic import BaseModel, field_validator
from typing import List


class Education(BaseModel):
    degree: str
    institution: str
    year: str


class Experience(BaseModel):
    company: str
    role: str
    duration: str
    description: str


class Project(BaseModel):
    name: str
    role: str
    technologies: List[str]
    description: str

    @field_validator("technologies", mode="before")
    @classmethod
    def convert_technologies_to_list(cls, value):

        if isinstance(value, str):
            return [
                technology.strip()
                for technology in value.split(",")
                if technology.strip()
            ]

        return value


class DocumentInformation(BaseModel):
    name: str
    email: str
    phone: str
    location: str
    skills: List[str]
    education: List[Education]
    experience: List[Experience]
    projects: List[Project]

    @field_validator("skills", mode="before")
    @classmethod
    def convert_skills_to_list(cls, value):

        if isinstance(value, str):
            return [
                skill.strip()
                for skill in value.split(",")
                if skill.strip()
            ]

        return value