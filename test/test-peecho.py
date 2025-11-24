#!/usr/bin/env python3
"""
Peecho Test API Script
Usage: python test-peecho.py <command> [order_id]
Commands: place, status
"""

import os
import sys
import json
import requests

# Configuration
# API_BASE = "https://private-anon-85e9819fa6-peechoapiv3.apiary-mock.com/rest/v3"
# API_BASE = "https://test.www.peecho.com/rest/v3"
API_BASE = "https://test.www.peecho.com/rest/v2"
TEMPLATE_FILE = "test/mockOrder.json"


class PeechoAPI:
    def __init__(self, api_key: str, secret_key: str):
        self.api_key = api_key
        self.secret_key = secret_key
        self.base_url = API_BASE

    def place_order(self, offering_id: str, pdf_url: str) -> dict:
        """Place a new order using the mockOrder.json template"""

        # Load and prepare order template
        print("Preparing order from template...")
        with open(TEMPLATE_FILE, 'r') as f:
            order_data = json.load(f)

        # Substitute placeholders
        order_json = json.dumps(order_data)
        order_json = order_json.replace("PLACEHOLDER_API_KEY", self.api_key)
        order_json = order_json.replace("PLACEHOLDER_OFFERING_ID", offering_id)
        order_json = order_json.replace("PLACEHOLDER_PDF_URL", pdf_url)
        order_data = json.loads(order_json)

        print("Sending order to Peecho test API...")
        print()

        # Log request details
        print("=== REQUEST DETAILS ===")
        print(f"URL: {self.base_url}/order/")
        print("Method: POST")
        print("Content-Type: application/json")
        print()
        print("Payload:")
        print(json.dumps(order_data, indent=2))
        print()

        # Make the API call
        print("=== SENDING REQUEST ===")
        try:
            response = requests.post(
                f"{self.base_url}/order/",
                json=order_data,
                headers={"Content-Type": "application/json"}
            )

            # Log response details
            print()
            print("=== RESPONSE DETAILS ===")
            print(f"HTTP Status Code: {response.status_code}")
            print()
            print("Full Response:")
            print(f"Status: {response.status_code}")
            print("Headers:")
            for key, value in response.headers.items():
                print(f"  {key}: {value}")
            print()
            print("Body:")
            try:
                print(json.dumps(response.json(), indent=2))
            except:
                print(response.text)
            print()

            # Check response
            if response.status_code in [200, 201]:
                print("Order placed successfully!")
                print()
                result = response.json()
                print(json.dumps(result, indent=2))

                # Extract order ID
                order_id = result.get('order_id') or result.get('id')
                if order_id:
                    print()
                    print(f"Order ID: {order_id}")
                    print(f"To check status: {sys.argv[0]} status {order_id}")

                return result
            else:
                print(f"Error: HTTP {response.status_code}")
                print()
                print("Response Body:")
                try:
                    print(json.dumps(response.json(), indent=2))
                except:
                    print(response.text)
                sys.exit(1)

        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            sys.exit(1)

    def get_order_status(self, order_id: str) -> dict:
        """Get the status of an existing order"""

        print(f"Fetching order status for ID: {order_id}")
        print()

        try:
            response = requests.get(
                f"{self.base_url}/order/details",
                params={
                    "merchantApiKey": self.api_key,
                    "orderId": order_id,
                    "orderReference": ""
                },
                headers={"Content-Type": "application/json"}
            )

            if response.status_code == 200:
                print("Order found!")
                print()
                result = response.json()
                print(json.dumps(result, indent=2))

                status = result.get('status')
                if status:
                    print()
                    print(f"Current Status: {status}")

                return result
            else:
                print(f"Error: HTTP {response.status_code}")
                try:
                    print(json.dumps(response.json(), indent=2))
                except:
                    print(response.text)
                sys.exit(1)

        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            sys.exit(1)


def check_env_vars():
    """Check if required environment variables are set"""
    required_vars = {
        'API_KEY': 'Your Peecho merchant API key',
        'SECRET_KEY': 'Your Peecho merchant secret key',
        'OFFERING_ID': 'The product offering ID',
        'PDF_URL': 'URL to your remotely accessible PDF file'
    }

    missing = []
    for var, description in required_vars.items():
        if not os.getenv(var):
            missing.append(f"  {var}: {description}")

    if missing:
        print("Error: Missing required environment variables:")
        print()
        print("\n".join(missing))
        print()
        print("Example: export API_KEY='your_api_key'")
        sys.exit(1)


def usage():
    """Display usage information"""
    print("Usage: python test-peecho.py <command> [order_id]")
    print()
    print("Commands:")
    print("  place                Place a new order using mockOrder.json template")
    print("  status <order_id>    Get status of an existing order")
    print()
    print("Environment variables required:")
    print("  API_KEY       Your Peecho merchant API key")
    print("  SECRET_KEY    Your Peecho merchant secret key")
    print("  OFFERING_ID   The product offering ID")
    print("  PDF_URL       URL to your remotely accessible PDF file")
    sys.exit(1)


def main():
    if len(sys.argv) < 2:
        usage()

    command = sys.argv[1]

    if command == 'place':
        check_env_vars()
        api = PeechoAPI(
            api_key=os.getenv('API_KEY'),
            secret_key=os.getenv('SECRET_KEY')
        )
        api.place_order(
            offering_id=os.getenv('OFFERING_ID'),
            pdf_url=os.getenv('PDF_URL')
        )

    elif command == 'status':
        if len(sys.argv) < 3:
            print("Error: Order ID required")
            usage()

        order_id = sys.argv[2]
        api = PeechoAPI(
            api_key=os.getenv('API_KEY'),
            secret_key=os.getenv('SECRET_KEY')
        )
        api.get_order_status(order_id)

    else:
        print(f"Unknown command: {command}")
        usage()


if __name__ == '__main__':
    main()
