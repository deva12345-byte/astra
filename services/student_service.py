from database import student_collection


def add_student_vector(student):

    document = f"""
    Name: {student.name}
    Phone: {student.phone}
    Place: {student.place}
    """

    student_collection.add(
        ids=[str(student.id)],
        documents=[document]
    )


def update_student_vector(student):

    student_collection.update(
        ids=[str(student.id)],
        documents=[
            f"""
            Name: {student.name}
            Phone: {student.phone}
            Place: {student.place}
            """
        ]
    )


def delete_student_vector(student_id):

    student_collection.delete(
        ids=[str(student_id)]
    )


def search_student(question):

    return student_collection.query(
        query_texts=[question],
        n_results=5
    )