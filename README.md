# Peecho API

## Notes
1. [Product Specifications -- Book dimensions](https://support.peecho.com/hc/en-us/articles/19730953142428-Hardcover-books-File-set-up-guideline)
1. [Peecho v3 API](https://peechoapiv3.docs.apiary.io/#)
1. [Test Peecho Dashboard](https://test.www.peecho.com/mio-dashboard/orders)
1. [Peecho How To](https://www.peecho.com/blog/how-to-place-your-first-peecho-api-order)

## GCP

### Upload to bucket
`gsutil cp myDoc.pdf gs://my-bucket`

### Auth as Service Account (local key file)
`gcloud auth activate-service-account --key-file=/path/to/key.json`

### Generate signed URL for Peecho Payload -- Example: 1-hour URL
`gsutil signurl -d 1h /path/to/key.json gs://my-bucket/my-document.pdf`


## Peecho
```bash
#/bin/bash

# Test API endpoint for offering list
curl --include \
     --header "Content-Type: application/json" \
  'https://private-anon-e52304abbc-peechoapiv3.apiary-mock.com/rest/v3/offering/list'

# Test API endpoint for product categories
curl --include \
     --header "Content-Type: application/json" \
  'https://private-anon-e52304abbc-peechoapiv3.apiary-mock.com/rest/v3/categories'

# Mock order
curl --include \
     --request POST \
     --header "Content-Type: application/json" \
     --data-binary "{
    \"merchant_api_key\": \"API_KEY\",
    \"purchase_order\" : \"\",
    \"currency\": \"EUR\",
    \"item_details\": [
        {
            \"item_reference\" : \"hardcover_22\",
            \"offering_id\": 233309,
            \"quantity\": 3,
            \"file_details\": {
                \"content_url\": \"https://calin-thumbnailer.s3-eu-west-1.amazonaws.com/wall-tiles-test.pdf\",
                \"content_width\": 210,
                \"content_height\": 29.7,
                \"number_of_pages\": 80,
                \"spine_details\":{
                    \"dynamic_spine_details\": {
                        \"text_font\":\"Arial\",
                        \"text_size\":10,
                        \"text_colour\":\"#77493f\",
                        \"text_top\":\"top text\",
                        \"text_center\":\"center text\",
                        \"text_bottom\":\"bottom text\"
                    }
                }
            }
        },
        {
            \"item_reference\" : \"hardcover_23\",
            \"offering_id\": 233309,
            \"quantity\": 2,
            \"file_details\": {
                \"content_url\": \"https://calin-thumbnailer.s3-eu-west-1.amazonaws.com/wall-tiles-test.pdf\",
                \"content_width\": 210,
                \"content_height\": 29.7,
                \"number_of_pages\": 80,
                \"spine_details\":{
                    \"custom_spine_url\":\"https://calin-thumbnailer.s3-eu-west-1.amazonaws.com/wall-tiles-test.pdf\"
                }
            }
        }
    ],
    \"address_details\": {
        \"email_address\": \"joshua@designy.com\",
        \"shipping_address\": {
            \"first_name\": \"Joshua\",
            \"last_name\": \"Grim\",
            \"address_line_1\": \"Test\",
            \"address_line_2\": 1,
            \"zip_code\": \"35100\",
            \"city\": \"Florida\",
            \"state\": null,
            \"country_code\": \"ARE\"
        }
    }
" \
'https://private-anon-e52304abbc-peechoapiv3.apiary-mock.com/rest/v3/order'
```