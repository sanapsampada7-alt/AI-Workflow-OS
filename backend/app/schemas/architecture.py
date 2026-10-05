from typing import List

from pydantic import BaseModel


class FrontendPage(BaseModel):
    name: str
    description: str


class FrontendArchitecture(BaseModel):
    framework: str
    pages: List[FrontendPage]


class BackendService(BaseModel):
    name: str
    technology: str
    description: str


class BackendArchitecture(BaseModel):
    framework: str
    services: List[BackendService]


class DatabaseTable(BaseModel):
    name: str
    purpose: str


class DatabaseArchitecture(BaseModel):
    type: str
    tables: List[DatabaseTable]


class ExternalService(BaseModel):
    name: str
    category: str
    description: str


class ArchitectureResponse(BaseModel):
    frontend: FrontendArchitecture
    backend: BackendArchitecture
    database: DatabaseArchitecture
    external_services: List[ExternalService]