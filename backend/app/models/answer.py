from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy import Text

from app.database.db import Base


class Answer(Base):

    __tablename__ = "answers"

    id = Column(Integer, primary_key=True)

    interview_session_id = Column(
        Integer,
        ForeignKey("interview_sessions.id")
    )

    question = Column(Text)

    answer = Column(Text)

    technical_score = Column(Integer)

    communication_score = Column(Integer)

    confidence_score = Column(Integer)

    feedback = Column(Text)