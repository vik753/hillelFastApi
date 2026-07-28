from sqlalchemy.orm import Mapped, mapped_column

from apps.core.base_models import BaseModel


class User(BaseModel):
    name: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
