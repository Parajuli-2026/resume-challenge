resource "aws_dynamodb_table" "visitor_table" {
  name         = "cloud-resume-visitors"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "id"

  attribute {
    name = "id"
    type = "S"
  }
}

resource "aws_dynamodb_table_item" "initial_count" {
  table_name = aws_dynamodb_table.visitor_table.name
  hash_key   = aws_dynamodb_table.visitor_table.hash_key

  item = jsonencode({
    id    = { S = "1" }
    views = { N = "0" }
  })

  lifecycle {
    ignore_changes = [item] # Prevents Terraform from resetting views back to 0 on future applies
  }
}
