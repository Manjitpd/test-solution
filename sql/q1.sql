select std.name from students std
join marks mrks on std.id = mrks.student_id
group by std.id = std.name
having MIN(mrks.score)>85;