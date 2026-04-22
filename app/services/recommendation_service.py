from app.extensions import SessionLocal
from app.models.recommendation import Recommendation
from app.models.request_log import RequestLog
from app.services.llm_service import generate_from_llm
from app.utils.parser import parse_llm_response

def create_recommendations(theme: str, total: int):
    session = SessionLocal()

    try:
        # Prompt LLM disesuaikan dengan topik jam
        prompt = f"""
        Dalam format JSON, buat {total} rekomendasi jam tangan atau jam dinding dengan tema "{theme}".
        Format:
        {{
            "recommendations": [
                {{"text": "..."}}
            ]
        }}
        """

        result = generate_from_llm(prompt)
        recommendations = parse_llm_response(result)

        # save request log
        req_log = RequestLog(theme=theme)
        session.add(req_log)
        session.commit()

        saved = []

        for item in recommendations:
            text = item.get("text")

            m = Recommendation(
                text=text,
                request_id=req_log.id
            )
            session.add(m)
            saved.append(text)

        session.commit()

        return saved

    except Exception as e:
        session.rollback()
        raise e

    finally:
        session.close()


def get_all_recommendations(page: int = 1, per_page: int = 100):
    session = SessionLocal()

    try:
        query = session.query(Recommendation)

        total = query.count()

        data = (
            query
            .order_by(Recommendation.id.desc())
            .offset((page - 1) * per_page)
            .limit(per_page)
            .all()
        )

        result = [
            {
                "id": m.id,
                "text": m.text,
                "created_at": m.created_at.isoformat()
            }
            for m in data
        ]

        return {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page,
            "data": result
        }

    finally:
        session.close()