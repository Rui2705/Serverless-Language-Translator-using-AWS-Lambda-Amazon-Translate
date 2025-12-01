# Serverless-Language-Translator-using-AWS-Lambda-Amazon-Translate

## Project Overview
This mini-project demonstrates how to build a serverless real-time Language Translation API using:
-AWS Lambda (serverless compute)
-Amazon Translate (ML translation service)
-API Gateway (HTTP API endpoint)
-IAM (permissions & security)
The API accepts input text and returns the translated output in any specified language.
No machine learning model training is required — Amazon Translate handles everything.

## Features
-Translate text between any two languages
-Fully serverless (no servers, no deployments required)
-Uses Amazon’s pre-trained ML model
-Highly scalable & cheap to use
-Easy to integrate into web or mobile apps

## Step-by-Step Setup Guide

### 1️⃣ Create IAM Role for Lambda
-Go to IAM → Roles → Create Role
-Select Lambda as the use case
-Attach permissions:
  - AmazonTranslateFullAccess
  - cloudWatchLogsFullAccess
-Name the role: lambda-translate-role

### 2️⃣ Create a New Lambda Function
-Go to AWS Lambda → Create Function
-Choose Author from scratch
-Name: language-translator
-Runtime: Python 3.x
-Assign existing role → choose lambda-translate-role
-Create function

### 3️⃣ Add Lambda Code
-Replace the default function code with:
```python
import json
import boto3

translate = boto3.client("translate")

def lambda_handler(event, context):
    try:
        body = event.get("body", "")
        if isinstance(body, str):
            body = json.loads(body)
    except Exception as e:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": str(e)})
        }

    text = body.get("text", "")
    target = body.get("target_lang", "es")
    source = body.get("source_lang", "en")

    if not text:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "Please send 'text'"})
        }

    response = translate.translate_text(
        Text=text,
        SourceLanguageCode=source,
        TargetLanguageCode=target
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "originalText": text,
            "translatedText": response["TranslatedText"],
            "source": source,
            "target": target
        })
    }
```

### 4️⃣ Create API Gateway Endpoint
-Go to API Gateway → Create API
-Choose HTTP API (faster + easier)
-Click Add Integration → Lambda
-Select your function: language-translator
-Create a route:
-POST /translate
-Attach the Lambda integration

### 5️⃣ Deploy the API
-Click Deploy API
-Create a new stage → name it dev
-Copy your API Invoke URL:
-https://your-api-id.execute-api.region.amazonaws.com/dev/translate

### 6️⃣ Test the API (Postman)
-Choose:
-Method: POST
```-URL:
https://your-api-id.execute-api.region.amazonaws.com/dev/translate
```
```Headers
Content-Type: application/json
```
```Body (JSON)
{
  "text": "Hello, how are you?",
  "source_lang": "en",
  "target_lang": "es"
}
```

```You will get:

{
  "originalText": "Hello",
  "translatedText": "Hola",
  "source": "en",
  "target": "es"
}

```

### Output Example
Input: "Hello"
Output: "Hola"

### Screenshot of the project

<img width="1920" height="840" alt="image" src="https://github.com/user-attachments/assets/20ac3450-3ec4-49c6-a2ce-ea736309123a" />

<img width="1920" height="883" alt="image" src="https://github.com/user-attachments/assets/b016c2cf-b6fb-4827-b5c3-f9cec8a13a4e" />

<img width="1920" height="888" alt="image" src="https://github.com/user-attachments/assets/67b3b8f4-06a8-4549-a600-156abd51bfa6" />

<img width="1920" height="1023" alt="image" src="https://github.com/user-attachments/assets/7e5d5e3b-cc8b-4fc2-ae66-56ab23a9fcc5" />




