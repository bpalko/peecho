#!/bin/bash

# Quick test to compare mock vs test endpoints

echo "=== Testing Mock Server ==="
echo "This should return a fake/example response without authentication:"
curl --include \
     --header "Content-Type: application/json" \
  'https://private-anon-e52304abbc-peechoapiv3.apiary-mock.com/rest/v3/offering/list'

echo ""
echo ""
echo "=== Testing Real Test Environment ==="
echo "This requires authentication and will show real test products:"
source .env
MERCHANT_API_KEY="${API_KEY}"
# The API key has to be set in the URl as Peecho is expecting merchantApiKey as a query parameter
# We can't send the API key in the header, nor in the body (GET).
# We are using HTTPS, so the API key will be encrypted in transit.
curl -s -X GET "https://test.www.peecho.com/rest/v3/offering/list?merchantApiKey=${MERCHANT_API_KEY}" \
  -H "Content-Type: application/json" | jq '.' 2>/dev/null || echo "No JSON response"
