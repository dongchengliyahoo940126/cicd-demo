# test_app.py - The "Test" Script
from app import generate_html

def test_html_content():
    output = generate_html()
    assert "Deployment Successful" in output
    assert "Built at" in output