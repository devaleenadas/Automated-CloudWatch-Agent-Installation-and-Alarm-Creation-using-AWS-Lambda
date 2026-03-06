import boto3

ec2 = boto3.client('ec2')
ssm = boto3.client('ssm')
cloudwatch = boto3.client('cloudwatch')

SNS_TOPIC_ARN = "your-sns-topic-arn"

def install_cloudwatch_agent(instance_id):

    commands = [
        "sudo apt update",
        "sudo apt install amazon-cloudwatch-agent -y",
        "sudo systemctl start amazon-cloudwatch-agent",
        "sudo systemctl enable amazon-cloudwatch-agent"
    ]

    ssm.send_command(
        InstanceIds=[instance_id],
        DocumentName="AWS-RunShellScript",
        Parameters={'commands': commands}
    )


def create_alarm(instance_id):

    cloudwatch.put_metric_alarm(
        AlarmName=f"{instance_id}-HighCPU",
        MetricName="CPUUtilization",
        Namespace="AWS/EC2",
        Statistic="Average",
        Period=300,
        EvaluationPeriods=1,
        Threshold=80,
        ComparisonOperator="GreaterThanThreshold",
        Dimensions=[{'Name': 'InstanceId','Value': instance_id}],
        AlarmActions=[SNS_TOPIC_ARN],
        Unit="Percent"
    )


def lambda_handler(event, context):

    instances = ec2.describe_instances()

    for reservation in instances['Reservations']:
        for instance in reservation['Instances']:

            instance_id = instance['InstanceId']

            install_cloudwatch_agent(instance_id)
            create_alarm(instance_id)

    return "Automation completed"
