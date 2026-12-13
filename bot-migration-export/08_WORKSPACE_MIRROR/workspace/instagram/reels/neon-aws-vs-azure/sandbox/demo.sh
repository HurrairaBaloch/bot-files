#!/bin/bash
# Real AWS CLI v2 output when a beginner uses Azure's word "vm" (fails at argument parsing, no credentials involved)
AWS=/tmp/awsv2/aws/dist/aws
$AWS --version
echo '$ aws vm create'
$AWS vm create 2>&1 | grep -v '^$' | head -1
echo '$ aws ec2 describe-instances   (EC2 = the AWS name for servers; command is valid, stops only at missing login)'
AWS_SHARED_CREDENTIALS_FILE=/dev/null AWS_CONFIG_FILE=/dev/null $AWS ec2 describe-instances --region us-east-1 2>&1 | grep -v '^$' | head -1
