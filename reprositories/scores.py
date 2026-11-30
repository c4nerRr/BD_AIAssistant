from database import connect


def fetch_scores(password):
    with connect(password) as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT result_id, actual_output, metric_name, score_value
                FROM demo2_allmodels
                ORDER BY score_value DESC, result_id, metric_id
            """)
            return cursor.fetchall()