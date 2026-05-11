import os

value = os.environ.get("STUDENT_NAME")

if value:
    print(f"Значення змінної STUDENT_NAME: {value}")
else:
    print("Змінна STUDENT_NAME не знайдена")
