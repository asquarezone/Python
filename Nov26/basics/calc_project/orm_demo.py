
import os

from datetime import date
from decimal import Decimal

from sqlalchemy import (
    create_engine,
    event,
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
    sessionmaker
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


if __name__ == "__main__":

    Base.metadata.create_all(bind=engine)

    print("\nDatabase tables created successfully!")

    with SessionLocal() as session:

        # -----------------------------------------
        # Add students
        # -----------------------------------------

        students = [
            Student(
                name="Rahul",
                email="rahul@gmail.com"
            ),
            Student(
                name="Anjali",
                email="anjali@gmail.com"
            )
        ]

        session.add_all(students)

        # -----------------------------------------
        # Add instructor
        # -----------------------------------------

        instructor = Instructor(
            name="Kiran"
        )

        # -----------------------------------------
        # Add courses
        # -----------------------------------------

        python_course = Course(
            title="python",
            fee=Decimal("15000.00")
        )

        gen_ai_course = Course(
            title="genai",
            fee=Decimal("40000.00")
        )

        instructor.courses.append(python_course)
        instructor.courses.append(gen_ai_course)

        session.add(instructor)

        session.commit()

        # -----------------------------------------
        # Get Rahul
        # -----------------------------------------

        student = session.scalars(
            select(Student).where(
                Student.email == "rahul@gmail.com"
            )
        ).one()

        # -----------------------------------------
        # Get courses
        # -----------------------------------------

        python_course = session.scalars(
            select(Course).where(
                Course.title == "python"
            )
        ).one()

        gen_ai_course = session.scalars(
            select(Course).where(
                Course.title == "genai"
            )
        ).one()

        # -----------------------------------------
        # Enroll Rahul in courses
        # -----------------------------------------

        enrollments = [
            Enrollment(
                student=student,
                course=python_course,
                enrollment_date=date.today()
            ),
            Enrollment(
                student=student,
                course=gen_ai_course,
                enrollment_date=date.today()
            )
        ]

        session.add_all(enrollments)

        session.commit()

        print("\nEnrollment completed successfully!")

        # -----------------------------------------
        # Display students
        # -----------------------------------------

        print("\nSTUDENTS")

        students = session.scalars(
            select(Student)
        ).all()

        for student in students:
            print(
                student.id,
                student.name,
                student.email
            )

        # -----------------------------------------
        # Display courses
        # -----------------------------------------

        print("\nCOURSES")

        courses = session.scalars(
            select(Course)
        ).all()

        for course in courses:
            print(
                course.id,
                course.title,
                course.fee,
                course.instructor.name
            )

        # -----------------------------------------
        # Display enrollments
        # -----------------------------------------

        print("\nENROLLMENTS")

        enrollments = session.scalars(
            select(Enrollment)
        ).all()

        for enrollment in enrollments:
            print(
                enrollment.id,
                enrollment.student.name if enrollment.student else "Student deleted",
                enrollment.course.title,
                enrollment.enrollment_date
            )
