SELECT
    track,
    COUNT(user_id) AS total_learners,
    ROUND(AVG((lessons_completed * 100.0) / lessons_total), 1) AS avg_completion_pct,
    ROUND(AVG(CASE WHEN (lessons_completed * 100.0) / lessons_total < 50 THEN 100.0 ELSE 0.0 END), 1) AS drop_off_rate_pct,
    ROUND(AVG(quiz_score), 1) AS avg_quiz_score
FROM learner_engagement
GROUP BY track
ORDER BY drop_off_rate_pct DESC;

SELECT
    track,
    module_name,
    COUNT(user_id) AS learners,
    ROUND(AVG((lessons_completed * 100.0) / lessons_total), 1) AS avg_completion_pct,
    ROUND(AVG(CASE WHEN (lessons_completed * 100.0) / lessons_total < 50 THEN 100.0 ELSE 0.0 END), 1) AS drop_off_rate_pct
FROM learner_engagement
GROUP BY track, module_name
HAVING AVG(CASE WHEN (lessons_completed * 100.0) / lessons_total < 50 THEN 100.0 ELSE 0.0 END) > 50.0
ORDER BY drop_off_rate_pct DESC;
