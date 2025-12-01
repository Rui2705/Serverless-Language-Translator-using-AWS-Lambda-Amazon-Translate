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
