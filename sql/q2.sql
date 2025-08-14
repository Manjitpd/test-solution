select std.department , AVG(mrks.score) AS average_score from student std
join marks mrks on std.id = mrks.student_id
group by std.department;