import os, boto3, uuid

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['DYNAMODB_TABLE'])

def create_item_service(data):
    name = data.get("name")
    if not name:
        return {"error": "Missing 'name'"}

    item_id = str(uuid.uuid4())

    try:
        table.put_item(
            Item={
                "itemId": item_id,
                "name": name
            }
        )
        response = table.get_item(Key={"itemId": item_id})
        item = response.get("Item", {})
    except Exception as e:
        return {"error": "Error creating item"}

    return {"item": item}

def get_item_service(item_id):
    try:
        response = table.get_item(
            Key = {"itemId": item_id}
        )
        item = response.get("Item")
        if not item:
            return {"error": "Item not found"}
    except Exception as e:
        return {"error": "Error retrieving item"}
    
    return {"item": item}

def get_items_service():
    try:
        scan_result = table.scan()
        items = scan_result.get("Items", [])

        response = []
        for item in items:
            response.append({
                "itemId": item.get("itemId"),
                "name": item.get("name")
            })
    except Exception as e:
        return {"error": "Error retrieving items"}
    
    return {"items": response}

def update_item_service(item_id, new_name):
    try:
        response = table.get_item(
            Key={"itemId": item_id}
        )

        item = response.get("Item")
        if not item:
            return {"error": "Item not found"}

        update_response = table.update_item(
            Key={"itemId": item_id},
            UpdateExpression="SET #n = :name",
            ExpressionAttributeNames={"#n": "name"},
            ExpressionAttributeValues={":name": new_name},
            ReturnValues='ALL_NEW'
        )

        updated_item = update_response.get("Attributes")
    except Exception as e:
        return {"error": "Error updating item"}

    return {"item": updated_item}

def delete_item_service(item_id):
    try:
        response = table.get_item(
            Key = {"itemId": item_id}
        )
        item = response.get("Item")
        if not item:
            return {"error": "Item not found"}
        
        table.delete_item(
            Key = {"itemId": item_id}
        )
    except Exception as e:
        return {"error": "Could not delete item"}
    
    return {"message": "Item deleted"}