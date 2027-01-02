-- Write your query below
with best_score as(
    select student_id
    ,exam_id
    ,score
    ,dense_rank() over (partition by student_id order by score DESC, exam_id) as highest_score
    from exam_results
)

select student_id
,exam_id
,score
from best_score
where highest_score = 1