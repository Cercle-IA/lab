"""
Vercel serverless function for text evaluation.
"""

from http.server import BaseHTTPRequestHandler
import json
import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from text_eval import TextEvaluator


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        """Handle POST request for text evaluation."""
        try:
            # Read request body
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            data = json.loads(body)

            # Extract parameters
            text = data.get('text', '')
            enable_readability = data.get('enable_readability', True)
            enable_coherence = data.get('enable_coherence', True)
            enable_sentiment = data.get('enable_sentiment', True)
            enable_bias = data.get('enable_bias', True)

            # Validate input
            if not text or not text.strip():
                self.send_error(400, 'Text is required')
                return

            # Initialize evaluator
            evaluator = TextEvaluator(
                enable_readability=enable_readability,
                enable_coherence=enable_coherence,
                enable_sentiment=enable_sentiment,
                enable_bias=enable_bias
            )

            # Evaluate text
            report = evaluator.evaluate(text)

            # Convert to dictionary
            response_data = report.to_dict()

            # Send response
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()

            self.wfile.write(json.dumps(response_data).encode('utf-8'))

        except json.JSONDecodeError:
            self.send_error(400, 'Invalid JSON')
        except Exception as e:
            self.send_error(500, str(e))

    def do_OPTIONS(self):
        """Handle CORS preflight request."""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
