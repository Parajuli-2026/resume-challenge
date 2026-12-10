import json
from decimal import Decimal
from unittest.mock import patch

import os

# Must come BEFORE importing lambda_function
os.environ.setdefault("AWS_DEFAULT_REGION", "us-east-1")
os.environ.setdefault("AWS_ACCESS_KEY_ID", "testing")
os.environ.setdefault("AWS_SECRET_ACCESS_KEY", "testing")
os.environ.setdefault("TABLE_NAME", "visitor-count-table")

import lambda_function


@patch.object(lambda_function, "table")
def test_lambda_handler_increments_views(mock_table):
    mock_table.update_item.return_value = {
        "Attributes": {"views": Decimal(42)}
    }

    response = lambda_function.lambda_handler({}, {})

    assert response["statusCode"] == 200
    body = json.loads(response["body"])
    assert body["views"] == 42
    mock_table.update_item.assert_called_once()
