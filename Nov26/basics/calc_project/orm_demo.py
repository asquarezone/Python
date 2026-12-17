
import os

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from decimal import Decimal
from sqlalchemy import String, ForeignKey, Numeric, Date, UniqueConstraint, CheckConstraint

from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship
)


DATABASE_URL = os.getenv(
    'DATABASE_URL',
    "sqlite:///institute.db"
)

engine = create_engine(
    DATABASE_URL,
    echo=True,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100))

    email: Mapped[str] = mapped_column(String(150), unique=True)

    enrollments: Mapped[list["Enrollment"]] = relationship(
        back_populates="student"
    )


class Instructor(Base):
    __tablename__ = "instructors"

    id: Mapped[int] = mapped_column(primary_key=True)
    
    name: Mapped[str] = mapped_column(String(100))

    courses: Mapped[list["Course"]] = relationship(
        back_populates="instructor",
        cascade="all, delete-orphan"
    )
    
class Course(Base):

    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(primary_key=True)
        
    title: Mapped[str] = mapped_column(String(100), unique=True)

    fee: Mapped[Decimal] = mapped_column(Numeric(10,2))

    instructor_id: Mapped[int] = mapped_column(
        ForeignKey("instructors.id")
    )

    instructor: Mapped["Instructor"] = relationship(
        back_populates="courses"
    )

    enrollments: Mapped[list["Enrollment"]] = relationship(
        back_populates="course"
    )

class Enrollment(Base):
    __tablename__ = "enrollments"

    id: Mapped[int] = mapped_column(primary_key=True)

    student_id: Mapped[int] = mapped_column(
        ForeignKey("students.id")
    )

    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id")
    )

    enrollment_date: Mapped[Date] = mapped_column(Date)

    student: Mapped["Student"] = relationship(
        back_populates="enrollments"
    )

    course: Mapped["Course"] = relationship(
        back_populates="enrollments"
    )

    __table_args__ = (
        CheckConstraint(
            "fee >= 0",
            name="ck_course_fee"
        )
    )


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
