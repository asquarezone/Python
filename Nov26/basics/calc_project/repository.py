
import os

from datetime import date
from decimal import Decimal
from typing import Generic, TypeVar

from sqlalchemy import (
    create_engine,
    select,
    String,
    ForeignKey,
    Numeric,
    Date,
    UniqueConstraint,
    CheckConstraint
)

from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker,
    Session
)


# ==================================================
# DATABASE CONFIGURATION
# ==================================================

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///institute.db"
)

engine = create_engine(
    DATABASE_URL,
    echo=True,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    bind=engine,
    expire_on_commit=False
)


# ==================================================
# BASE MODEL
# ==================================================

class Base(DeclarativeBase):
    pass


# ==================================================
# DATABASE MODELS
# ==================================================

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100))

    email: Mapped[str] = mapped_column(
        String(150),
        unique=True
    )

    enrollments: Mapped[list["Enrollment"]] = relationship(
        back_populates="student"
    )


class Instructor(Base):
    __tablename__ = "instructors"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100))

    courses: Mapped[list["Course"]] = relationship(
        back_populates="instructor"
    )


class Course(Base):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(String(100), unique=True)

    fee: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    instructor_id: Mapped[int] = mapped_column(
        ForeignKey("instructors.id")
    )

    instructor: Mapped["Instructor"] = relationship(
        back_populates="courses"
    )

    enrollments: Mapped[list["Enrollment"]] = relationship(
        back_populates="course",
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "fee >= 0",
            name="ck_course_fee"
        ),
    )


class Enrollment(Base):
    __tablename__ = "enrollments"

    id: Mapped[int] = mapped_column(primary_key=True)

    student_id: Mapped[int | None] = mapped_column(
        ForeignKey("students.id"),
        nullable=True
    )

    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id")
    )

    enrollment_date: Mapped[date] = mapped_column(Date)

    student: Mapped["Student | None"] = relationship(
        back_populates="enrollments"
    )

    course: Mapped["Course"] = relationship(
        back_populates="enrollments"
    )

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "course_id",
            name="uq_student_course"
        ),
    )


# ==================================================
# GENERIC BASE REPOSITORY
# ==================================================

T = TypeVar("T")


class BaseRepository(Generic[T]):

    def __init__(self, session: Session, model):
        self.session = session
        self.model = model

    def add(self, obj: T) -> T:
        self.session.add(obj)
        return obj

    def get_by_id(self, record_id: int) -> T | None:
        return self.session.get(self.model, record_id)

    def get_all(self) -> list[T]:
        return list(
            self.session.scalars(
                select(self.model)
            ).all()
        )

    def delete(self, obj: T) -> None:
        self.session.delete(obj)


# ==================================================
# STUDENT REPOSITORY
# ==================================================

class StudentRepository(BaseRepository[Student]):

    def __init__(self, session: Session):
        super().__init__(session, Student)

    def get_by_email(self, email: str) -> Student | None:

        return self.session.scalars(
            select(Student).where(
                Student.email == email
            )
        ).one_or_none()


# ==================================================
# INSTRUCTOR REPOSITORY
# ==================================================

class InstructorRepository(BaseRepository[Instructor]):

    def __init__(self, session: Session):
        super().__init__(session, Instructor)

    def get_by_name(self, name: str) -> Instructor | None:

        return self.session.scalars(
            select(Instructor).where(
                Instructor.name == name
            )
        ).one_or_none()


# ==================================================
# COURSE REPOSITORY
# ==================================================

class CourseRepository(BaseRepository[Course]):

    def __init__(self, session: Session):
        super().__init__(session, Course)

    def get_by_title(self, title: str) -> Course | None:

        return self.session.scalars(
            select(Course).where(
                Course.title == title
            )
        ).one_or_none()


# ==================================================
# ENROLLMENT REPOSITORY
# ==================================================

class EnrollmentRepository(BaseRepository[Enrollment]):

    def __init__(self, session: Session):
        super().__init__(session, Enrollment)

    def get_by_student_and_course(
        self,
        student_id: int,
        course_id: int
    ) -> Enrollment | None:

        return self.session.scalars(
            select(Enrollment).where(
                Enrollment.student_id == student_id,
                Enrollment.course_id == course_id
            )
        ).one_or_none()


# ==================================================
# DATABASE INITIALIZATION
# ==================================================

def create_tables() -> None:
    Base.metadata.create_all(bind=engine)
