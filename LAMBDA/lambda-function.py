import boto3
import os
from PIL import Image
from io import BytesIO

s3 = boto3.client('s3')

def lambda_handler(event, context):
    # Get the bucket and key from the S3 event
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    
    # Download the image from S3
    response = s3.get_object(Bucket=bucket, Key=key)
    image_data = response['Body'].read()
    
    # Open the image using PIL
    image = Image.open(BytesIO(image_data))
    
    # Resize to 100x100 (maintain aspect ratio)
    image.thumbnail((100, 100))
    
    # Save the resized image to a buffer
    buffer = BytesIO()
    image.save(buffer, format=image.format or 'JPEG')
    buffer.seek(0)
    
    # Upload the resized image back to S3 with a "resized-" prefix
    new_key = f"resized-{key}"
    s3.put_object(
        Bucket=bucket,
        Key=new_key,
        Body=buffer,
        ContentType='image/jpeg'
    )
    
    return {
        'statusCode': 200,
        'body': f'Image resized and saved as {new_key}'
    }