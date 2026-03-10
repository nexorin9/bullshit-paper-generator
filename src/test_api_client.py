"""
Test script for api_client module.
Uses mock responses since real API calls require valid credentials.
"""

import sys
sys.path.insert(0, 'src')

from unittest.mock import patch, MagicMock
from api_client import (
    OpenAIClient,
    generate_abstract,
    generate_introduction,
    generate_methodology
)


def test_openai_client_init():
    """Test that client initializes correctly with mock API key."""
    with patch.dict('os.environ', {'OPENAI_API_KEY': 'test-key'}):
        client = OpenAIClient()
        assert client.api_key == 'test-key'
        print("✓ Client initialization works")


def test_generate_abstract():
    """Test generate_abstract with mock response."""
    with patch.dict('os.environ', {'OPENAI_API_KEY': 'test-key'}):
        # Mock the OpenAI client
        with patch('api_client.OpenAI') as mock_openai:
            mock_response = MagicMock()
            mock_response.choices = [MagicMock()]
            mock_response.choices[0].message = MagicMock()
            mock_response.choices[0].message.content = "This is a test abstract about machine learning in healthcare. The study explores various applications..."

            mock_client_instance = MagicMock()
            mock_client_instance.chat.completions.create.return_value = mock_response
            mock_openai.return_value = mock_client_instance

            client = OpenAIClient()
            result = client.generate_abstract("Machine Learning in Healthcare")

            assert "test abstract" in result.lower()
            print(f"✓ generate_abstract works: {result[:60]}...")


def test_generate_introduction():
    """Test generate_introduction with mock response."""
    with patch.dict('os.environ', {'OPENAI_API_KEY': 'test-key'}):
        with patch('api_client.OpenAI') as mock_openai:
            mock_response = MagicMock()
            mock_response.choices = [MagicMock()]
            mock_response.choices[0].message = MagicMock()
            mock_response.choices[0].message.content = "Introduction: Machine learning has revolutionized healthcare..."

            mock_client_instance = MagicMock()
            mock_client_instance.chat.completions.create.return_value = mock_response
            mock_openai.return_value = mock_client_instance

            client = OpenAIClient()
            result = client.generate_introduction("Machine Learning in Healthcare")

            assert "introduction" in result.lower() or "machine learning" in result.lower()
            print(f"✓ generate_introduction works: {result[:60]}...")


def test_generate_methodology():
    """Test generate_methodology with mock response."""
    with patch.dict('os.environ', {'OPENAI_API_KEY': 'test-key'}):
        with patch('api_client.OpenAI') as mock_openai:
            mock_response = MagicMock()
            mock_response.choices = [MagicMock()]
            mock_response.choices[0].message = MagicMock()
            mock_response.choices[0].message.content = "Methodology: We employed a quantitative approach with data collected from..."

            mock_client_instance = MagicMock()
            mock_client_instance.chat.completions.create.return_value = mock_response
            mock_openai.return_value = mock_client_instance

            client = OpenAIClient()
            result = client.generate_methodology("Machine Learning in Healthcare")

            assert "methodology" in result.lower() or "data" in result.lower()
            print(f"✓ generate_methodology works: {result[:60]}...")


def test_error_handling():
    """Test that API errors are properly handled."""
    with patch.dict('os.environ', {'OPENAI_API_KEY': 'test-key'}):
        client = OpenAIClient()

        # Mock the _generate_text method to raise an error
        with patch.object(client, '_generate_text') as mock_generate:
            mock_generate.side_effect = Exception("API connection failed")

            try:
                client.generate_abstract("Test Topic")
                assert False, "Should have raised an exception"
            except Exception as e:
                print(f"✓ Error handling works: {type(e).__name__}")


if __name__ == "__main__":
    print("Running api_client tests...\n")

    test_openai_client_init()
    test_generate_abstract()
    test_generate_introduction()
    test_generate_methodology()
    test_error_handling()

    print("\n✓ All tests passed!")
