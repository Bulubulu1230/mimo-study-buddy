"""Tests for StudyBuddyEngine."""
import asyncio
import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from src.core.engine import StudyBuddyEngine
from src.utils.helpers import extract_subject, format_steps, estimate_difficulty


def test_extract_subject():
    assert extract_subject("Solve the equation x^2 + 3x - 4 = 0") == "Mathematics"
    assert extract_subject("What is the velocity of a falling object?") == "Physics"
    assert extract_subject("Who wrote Romeo and Juliet?") == "Literature"
    assert extract_subject("Random question about nothing") == "General"


def test_format_steps():
    steps = [{"explanation": "First, identify the variables", "formula_if_any": "x = y + 2"}]
    result = format_steps(steps)
    assert "Step 1" in result
    assert "identify" in result


def test_estimate_difficulty():
    assert estimate_difficulty("What is 2+2?") == "Easy"
    assert estimate_difficulty("Explain the integral of a function with respect to time") == "Hard"


def test_engine_init():
    engine = StudyBuddyEngine()
    assert engine.model == "MiMo-V2.5"
    assert "xiaomi.com" in engine.api_url
