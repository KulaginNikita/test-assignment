## Описание реализации БД

### Основные сущности


- `students(id, name, class_id)` — ученик
- `parents(id, name, phone_number)` — родитель
- `teachers(id, name)` — учитель
- `classes(id, name, class_teacher_id)` — школьный класс


Помимо основных сущностей, обязательных по заданию, добавлены дополнительные для лучшей реализации поставленной задачи и соблюдения правил проектирования БД.


### Учебный процесс:

- `courses(id, name, department_id)` — учебный предмет
- `course_offering(id, class_id, course_id, teacher_id)` — кому и кем читается курс
- `lessons(id, course_offering_id, lesson_date, lesson_start, lesson_end)` — урок в рамках
- `attendances(student_id, lesson_id, attendance)` — факт посещаемости
- `grades(id, student_id, lesson_id, grade_value, grade_type, comment)` — оценки за урок
- `departments(id, name)` — кафедра

Основной связующей таблицей является `course_offering`, связывающая учителя, класс и предмет.

### Enums

- `AttendanceStatus` = { PRESENT, ABSENT, LATE, EXCUSED }  
- `GradeType`        = { CLASSWORK, HOMEWORK, TEST, EXAM, PROJECT }


### Связующие (M:N):

- `student_parents(student_id, parent_id, relationship_type)` — связь ученик <> родитель
- `department_teachers(department_id, teacher_id)` — принадлежность учителя к кафедрам

У ребенка два родителя, а у родителя может быть больше 1 ребенка.  
Учитель может работать на нескольких кафедрах.


### Нормализация

БД проектировалась, исходя из соблюдений 3НФ, но фактически соблюдены требования и BCNF.


### Ключевые допущения

- Урок всегда относится к одному course_offering.
- Замена учителя на конкретном уроке невозможна.
- Переводы между классами невозможны.

Допущения намеренны, чтобы не усложнять учебную реализаци.

![alt text](ER.png)