import pytest
from unittest.mock import AsyncMock, patch
from app.brain.tools import SearchTool, ContextTool

@pytest.mark.asyncio
async def test_search_tool_brave_mock():
    with patch("app.brain.tools.settings") as mock_settings:
        mock_settings.brave_search_api_key = "fake_key"
        
        tool = SearchTool()
        
        # Mock httpx response
        mock_response = AsyncMock()
        mock_response.json.return_value = {
            "web": {
                "results": [
                    {"title": "Test Result", "description": "Desc", "url": "http://test.com"}
                ]
            }
        }
        mock_response.raise_for_status = lambda: None
        
        tool.client.get = AsyncMock(return_value=mock_response)
        
        result = await tool.search("test query")
        assert "Test Result" in result
        assert "http://test.com" in result

@pytest.mark.asyncio
async def test_search_tool_fallback():
    with patch("app.brain.tools.settings") as mock_settings:
        mock_settings.brave_search_api_key = None
        
        tool = SearchTool()
        result = await tool.search("test query")
        assert "Recherche Web non configurée" in result

def test_context_tool():
    context = ContextTool.get_context()
    assert "Date:" in context
    assert "Heure:" in context
    assert "Lieu: Terre" in context
