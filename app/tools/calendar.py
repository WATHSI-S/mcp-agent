"""Calendar tool: add/list/delete events with SQLite persistence."""

import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, String, Text
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class CalendarEvent(Base):
    __tablename__ = "calendar_events"

    id = Column(String(32), primary_key=True, default=lambda: uuid.uuid4().hex[:12])
    title = Column(String(256), nullable=False)
    date = Column(String(16), nullable=False, index=True)  # YYYY-MM-DD
    time = Column(String(8), nullable=False)  # HH:MM
    description = Column(Text, default="")
    created_at = Column(String(32), default=lambda: datetime.now(timezone.utc).isoformat())


async def add_event(title: str, date: str, time: str, description: str = "") -> dict:
    _validate_date(date)
    _validate_time(time)

    if not title or not title.strip():
        raise ValueError("Title must not be empty")

    from app.db.database import async_session

    event = CalendarEvent(
        title=title.strip(),
        date=date,
        time=time,
        description=description.strip(),
    )
    async with async_session() as session:
        session.add(event)
        await session.commit()
        return {
            "status": "success",
            "event_id": event.id,
            "title": title.strip(),
            "date": date,
            "time": time,
        }


async def list_events(date: str | None = None, limit: int = 50) -> dict:
    from sqlalchemy import select
    from app.db.database import async_session

    async with async_session() as session:
        stmt = (
            select(CalendarEvent)
            .order_by(CalendarEvent.date, CalendarEvent.time)
            .limit(min(limit, 100))
        )
        if date:
            _validate_date(date)
            stmt = stmt.where(CalendarEvent.date == date)
        result = await session.execute(stmt)
        events = result.scalars().all()
        return {
            "events": [
                {
                    "event_id": e.id,
                    "title": e.title,
                    "date": e.date,
                    "time": e.time,
                    "description": e.description,
                }
                for e in events
            ],
            "count": len(events),
        }


async def delete_event(event_id: str) -> dict:
    from sqlalchemy import select
    from app.db.database import async_session

    if not event_id or not event_id.strip():
        return {"status": "error", "message": "Event ID must not be empty"}

    async with async_session() as session:
        result = await session.execute(
            select(CalendarEvent).where(CalendarEvent.id == event_id.strip())
        )
        event = result.scalar_one_or_none()
        if event is None:
            return {"status": "error", "message": f"Event '{event_id}' not found"}
        await session.delete(event)
        await session.commit()
        return {"status": "success", "message": f"Event '{event_id}' deleted"}


def _validate_date(date: str):
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise ValueError(f"Invalid date format: '{date}'. Use YYYY-MM-DD.")


def _validate_time(time: str):
    try:
        datetime.strptime(time, "%H:%M")
    except ValueError:
        raise ValueError(f"Invalid time format: '{time}'. Use HH:MM (24h).")
