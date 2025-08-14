select std.name, AVG(mrks.score) as average_score
from students std
join marks mrks on std.id = mrks.student_id
where std.admission_date >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
group by std.id , std.name
having average_score > 80;