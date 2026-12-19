
from datetime import date
from decimal import Decimal

from repository import (
    SessionLocal,
    create_tables,
    Student,
    Instructor,
    Course,
    Enrollment,
    StudentRepository,
    InstructorRepository,
    CourseRepository,
    EnrollmentRepository
)


def main():

    create_tables()

    with SessionLocal() as session:

        try:

            # Initialize repositories

            student_repo = StudentRepository(session)
            instructor_repo = InstructorRepository(session)
            course_repo = CourseRepository(session)
            enrollment_repo = EnrollmentRepository(session)

            # Add students

            student_data = [
                ("Rahul", "rahul@gmail.com"),
                ("Anjali", "anjali@gmail.com")
            ]

            for name, email in student_data:

                if student_repo.get_by_email(email) is None:

                    student_repo.add(
                        Student(name=name, email=email)
                    )

            # Add instructor

            instructor = instructor_repo.get_by_name("Kiran")

            if instructor is None:

                instructor = Instructor(name="Kiran")
                instructor_repo.add(instructor)

            session.flush()

            # Add courses

            course_data = [
                ("python", Decimal("15000.00")),
                ("genai", Decimal("40000.00"))
            ]

            for title, fee in course_data:

                if course_repo.get_by_title(title) is None:

                    course_repo.add(
                        Course(
                            title=title,
                            fee=fee,
                            instructor=instructor
                        )
                    )

            session.flush()

            # Get Rahul

            student = student_repo.get_by_email(
                "rahul@gmail.com"
            )

            # Enroll Rahul

            for title in ["python", "genai"]:

                course = course_repo.get_by_title(title)

                if enrollment_repo.get_by_student_and_course(
                    student.id,
                    course.id
                ) is None:

                    enrollment_repo.add(
                        Enrollment(
                            student=student,
                            course=course,
                            enrollment_date=date.today()
                        )
                    )

            session.commit()

            # Display students

            print("\nSTUDENTS")

            for student in student_repo.get_all():

                print(
                    student.id,
                    student.name,
                    student.email
                )

            # Display courses

            print("\nCOURSES")

            for course in course_repo.get_all():

                print(
                    course.id,
                    course.title,
                    course.fee,
                    course.instructor.name
                )

            # Display enrollments

            print("\nENROLLMENTS")

            for enrollment in enrollment_repo.get_all():

                print(
                    enrollment.id,
                    enrollment.student.name
                    if enrollment.student else "Student deleted",
                    enrollment.course.title,
                    enrollment.enrollment_date
                )

        except Exception:
            session.rollback()
            raise


if __name__ == "__main__":
    main()
