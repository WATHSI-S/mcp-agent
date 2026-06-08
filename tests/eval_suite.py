"""Evaluation suite: 30 test cases for mcp-agent tools.

Usage:
    pytest tests/eval_suite.py -v
"""

import pytest

from app.tools.weather import get_weather
from app.tools.news import search_news
from app.tools.calculator import calculate
from app.tools.calendar import add_event, list_events, delete_event


# ═══════════════════════════════════════════
# Weather (6 tests)
# ═══════════════════════════════════════════

class TestWeather:
    def test_valid_city_metric(self):
        """W1: Valid city returns metric weather data."""
        r = get_weather("Beijing")
        assert r["status"] == "success"
        assert r["city"] == "Beijing"
        assert "C" in r["temperature"]
        assert "%" in r["humidity"]
        assert "km/h" in r["wind_speed"]

    def test_imperial_units(self):
        """W2: London in imperial returns Fahrenheit and mph."""
        r = get_weather("London", units="imperial")
        assert r["status"] == "success"
        assert r["city"] == "London"
        assert "F" in r["temperature"]
        assert "mph" in r["wind_speed"]

    def test_case_insensitive_city(self):
        """W3: Mixed-case city name is matched correctly."""
        r = get_weather("nEw yOrK")
        assert r["status"] == "success"
        assert r["city"] == "New York"

    def test_unknown_city_returns_error(self):
        """W4: Unknown city returns error with available cities list."""
        r = get_weather("Atlantis")
        assert r["status"] == "error"
        assert "not found" in r["message"]
        assert "beijing" in r["message"]  # lists available cities

    def test_default_units_is_metric(self):
        """W5: Default units is metric."""
        r = get_weather("Tokyo")
        assert r["status"] == "success"
        assert "C" in r["temperature"]

    def test_all_20_cities_exist(self):
        """W6: All 20 cities return success."""
        from app.tools.weather import CITY_WEATHER
        for city_key in CITY_WEATHER:
            r = get_weather(city_key)
            assert r["status"] == "success", f"Failed for city: {city_key}"
            assert r["temperature"]
            assert r["condition"]


# ═══════════════════════════════════════════
# News (6 tests)
# ═══════════════════════════════════════════

class TestNews:
    def test_keyword_search_returns_results(self):
        """N1: Keyword 'AI' returns multiple relevant results."""
        r = search_news("AI")
        assert r["status"] == "success"
        assert r["count"] >= 1
        for a in r["articles"]:
            assert "ai" in (a["title"] + a["summary"]).lower()

    def test_limit_truncates_results(self):
        """N2: limit=3 returns at most 3 results."""
        r = search_news("AI", limit=3)
        assert r["status"] == "success"
        assert r["count"] <= 3

    def test_source_filter(self):
        """N3: source='TechCrunch' only returns TechCrunch articles."""
        r = search_news("AI", source="TechCrunch")
        assert r["status"] == "success"
        for a in r["articles"]:
            assert a["source"] == "TechCrunch"

    def test_empty_keyword_returns_error(self):
        """N4: Empty keyword returns error."""
        r = search_news("")
        assert r["status"] == "error"
        assert "not be empty" in r["message"]

    def test_no_results_for_obscure_keyword(self):
        """N5: Obscure keyword returns empty list with message."""
        r = search_news("zzzznotexistszzzz")
        assert r["status"] == "success"
        assert r["count"] == 0
        assert "No articles" in r["message"]

    def test_chinese_keyword_search(self):
        """N6: Chinese keyword search works."""
        r = search_news("人工智能")
        assert r["status"] == "success"
        assert r["count"] >= 1
        assert r["keyword"] == "人工智能"


# ═══════════════════════════════════════════
# Calendar (9 tests)
# ═══════════════════════════════════════════

class TestCalendar:
    @pytest.mark.asyncio
    async def test_add_and_list_events(self):
        """C1: Add 2 events, then list returns both."""
        e1 = await add_event("Meeting", "2026-06-10", "14:30", "Team sync")
        e2 = await add_event("Dinner", "2026-06-10", "19:00")
        assert e1["status"] == "success"
        assert e2["status"] == "success"

        r = await list_events()
        assert r["count"] == 2
        titles = {e["title"] for e in r["events"]}
        assert titles == {"Meeting", "Dinner"}

    @pytest.mark.asyncio
    async def test_add_event_returns_valid_id(self):
        """C2: Adding an event returns success with a valid event_id."""
        r = await add_event("Doctor", "2026-07-15", "10:00", "Checkup")
        assert r["status"] == "success"
        assert len(r["event_id"]) == 12
        assert r["title"] == "Doctor"
        assert r["date"] == "2026-07-15"

    @pytest.mark.asyncio
    async def test_list_events_filtered_by_date(self):
        """C3: list_events with date filter returns only matching events."""
        await add_event("Event A", "2026-08-01", "09:00")
        await add_event("Event B", "2026-08-02", "10:00")
        await add_event("Event C", "2026-08-01", "14:00")

        r = await list_events(date="2026-08-01")
        assert r["count"] == 2
        for e in r["events"]:
            assert e["date"] == "2026-08-01"

    @pytest.mark.asyncio
    async def test_delete_existing_event(self):
        """C4: Deleting an existing event succeeds and removes it."""
        e = await add_event("Temp", "2026-09-01", "12:00")
        event_id = e["event_id"]

        d = await delete_event(event_id)
        assert d["status"] == "success"

        r = await list_events()
        assert r["count"] == 0

    @pytest.mark.asyncio
    async def test_delete_nonexistent_event(self):
        """C5: Deleting non-existent event returns error."""
        r = await delete_event("nonexistent123")
        assert r["status"] == "error"
        assert "not found" in r["message"]

    @pytest.mark.asyncio
    async def test_invalid_date_format_raises_error(self):
        """C6: Invalid date format raises ValueError."""
        with pytest.raises(ValueError, match="Invalid date format"):
            await add_event("Test", "06-10-2026", "14:00")

    @pytest.mark.asyncio
    async def test_invalid_time_format_raises_error(self):
        """C7: Invalid time format raises ValueError."""
        with pytest.raises(ValueError, match="Invalid time format"):
            await add_event("Test", "2026-06-10", "25:99")

    @pytest.mark.asyncio
    async def test_list_empty_returns_nothing(self):
        """C8: Listing with no events returns empty list."""
        r = await list_events()
        assert r["count"] == 0
        assert r["events"] == []

    @pytest.mark.asyncio
    async def test_add_event_empty_title_raises_error(self):
        """C9: Empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title must not be empty"):
            await add_event("", "2026-06-10", "14:00")
        with pytest.raises(ValueError, match="Title must not be empty"):
            await add_event("   ", "2026-06-10", "14:00")


# ═══════════════════════════════════════════
# Calculator (9 tests)
# ═══════════════════════════════════════════

class TestCalculator:
    def test_simple_addition(self):
        """M1: Simple addition."""
        r = calculate("2 + 3")
        assert r["status"] == "success"
        assert r["result"] == 5

    def test_operator_precedence(self):
        """M2: Multiplication before addition."""
        r = calculate("2 + 3 * 4")
        assert r["status"] == "success"
        assert r["result"] == 14

    def test_parentheses_override_precedence(self):
        """M3: Parentheses override operator precedence."""
        r = calculate("(2 + 3) * 4")
        assert r["status"] == "success"
        assert r["result"] == 20

    def test_sqrt_function(self):
        """M4: sqrt function works."""
        r = calculate("sqrt(144)")
        assert r["status"] == "success"
        assert r["result"] == 12.0

    def test_floating_point_division(self):
        """M5: Division returns float."""
        r = calculate("10 / 3")
        assert r["status"] == "success"
        assert abs(r["result"] - 3.333333) < 0.001

    def test_abs_negative_number(self):
        """M6: abs() of negative number returns positive."""
        r = calculate("abs(-5)")
        assert r["status"] == "success"
        assert r["result"] == 5

    def test_divide_by_zero_returns_error(self):
        """M7: Division by zero returns error."""
        r = calculate("1 / 0")
        assert r["status"] == "error"
        assert "Division by zero" in r["message"]

    def test_invalid_syntax_returns_error(self):
        """M8: Invalid syntax returns error."""
        r = calculate("2 +* 3")
        assert r["status"] == "error"
        assert "Invalid expression" in r["message"]

    def test_dangerous_code_blocked(self):
        """M9: Dangerous __import__ expression is blocked."""
        r = calculate("__import__('os').system('ls')")
        assert r["status"] == "error"
        assert "Invalid expression" in r["message"] or "not allowed" in r["message"]
