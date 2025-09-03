import json
from marshmallow import ValidationError
from .schema import CreateItemSchema, ItemSchema
from .service import (
    create_item_service,
    delete_item_service, 
    get_item_service,
    get_items_service,
    update_item_service
)


def create_item(event, context):
    try:
        data = CreateItemSchema().load(json.loads(event["body"]))
    except ValidationError as err:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": err.messages})
        }

    result = create_item_service(data)


    if "error" in result:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": result["error"]})
        }

    return {
        "statusCode": 201,
        "body": json.dumps(result)
    }


def get_item(event, context):
    try:
        validated = ItemSchema(only=("item_id",)).load({"item_id": event["pathParameters"]["id"]})
        item_id = validated["item_id"]
    except ValidationError as err:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": err.messages})
        }

    result = get_item_service(item_id)

    if "error" in result:
        status_code = 404 if result["error"] == "Item not found" else 400
        return {
            "statusCode": status_code,
            "body": json.dumps({"error": result["error"]})
        }

    return {
        "statusCode": 200,
        "body": json.dumps(result)
    }


def get_items(event, context):
    result = get_items_service()

    if "error" in result:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": result["error"]})
        }
    
    return {
        "statusCode": 200,
        "body": json.dumps(result)
    }


def update_item(event, context):
    # Validate item_id from path params
    try:
        validated = ItemSchema(only=("item_id",)).load({"item_id": event["pathParameters"]["id"]})
        item_id = validated["item_id"]
    except ValidationError as err:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": err.messages})
        }

    # Validate body input (name)
    try:
        data = CreateItemSchema().load(json.loads(event["body"]))
        new_name = data["name"]
    except ValidationError as err:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": err.messages})
        }

    new_item = update_item_service(item_id, new_name)

    if "error" in new_item:
        status_code = 404 if new_item["error"] == "Item not found" else 400
        return {
            "statusCode": status_code,
            "body": json.dumps({"error": new_item["error"]})
        }

    return {
        "statusCode": 200,
        "body": json.dumps(new_item)
    }


def delete_item(event, context):
    # Validate item_id from path parameters
    try:
        validated = ItemSchema(only=("item_id",)).load({"item_id": event["pathParameters"]["id"]})
        item_id = validated["item_id"]
    except ValidationError as err:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": err.messages})
        }

    result = delete_item_service(item_id)

    if "error" in result:
        status_code = 404 if result["error"] == "Item not found" else 400
        return {
            "statusCode": status_code,
            "body": json.dumps({"error": result["error"]})
        }

    return {
        "statusCode": 200,
        "body": json.dumps(result)
    }