output "cloudfront_domain_name" {
  description = "Update your Namecheap ALIAS/CNAME records to point to this domain"
  value       = aws_cloudfront_distribution.cdn.domain_name
}

output "api_endpoint" {
  description = "Paste this URL into your frontend script.js"
  value       = "${aws_apigatewayv2_api.http_api.api_endpoint}/count"
}
