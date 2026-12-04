% Prolog database for Student-Teacher-Subject Code.

student(101, "Arun").
student(102, "Bala").
student(103, "Divya").

teacher("Mr_Kumar", "CS101").
teacher("Ms_Priya", "CS102").

subject("CS101", "Artificial_Intelligence").
subject("CS102", "Machine_Learning").

enrolled(101, "CS101").
enrolled(102, "CS102").
enrolled(103, "CS101").

% Find a student's name, teacher and subject:
student_details(ID, Name, Teacher, Subject) :-
    student(ID, Name),
    enrolled(ID, Code),
    teacher(Teacher, Code),
    subject(Code, Subject).

% Example query:
% ?- student_details(101, Name, Teacher, Subject).
