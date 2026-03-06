# AWS CloudWatch Automation using Lambda

## Project Overview

This project demonstrates how to automate AWS server monitoring using Lambda.

The automation performs the following tasks:

- Installs CloudWatch Agent automatically on EC2 instances
- Collects system metrics
- Creates CloudWatch alarms automatically
- Sends email notifications when thresholds are exceeded

## AWS Services Used

- Amazon VPC
- Amazon EC2
- AWS Lambda
- Amazon CloudWatch
- Amazon SNS
- AWS Systems Manager

## Architecture

EC2 Instance  
↓  
Lambda Function  
↓  
SSM installs CloudWatch Agent  
↓  
CloudWatch collects metrics  
↓  
CloudWatch Alarm  
↓  
SNS Email Notification

## Features

- Automated monitoring setup
- Automatic alarm creation
- Server health monitoring
- Email alert notification
- Infrastructure automation

## Project Workflow

1. Create VPC network
2. Launch EC2 instance
3. Attach IAM role
4. Create SNS topic for alerts
5. Deploy Lambda automation
6. Lambda installs CloudWatch agent using SSM
7. Lambda creates CloudWatch alarms

## Alarm Metrics

- CPU Utilization
- Memory Usage
- Disk Usage

## Example Alarm

CPU Utilization > 80%

## Lambda Automation Script Location
